"""
HubSpot Incremental Sync (FinOps Edition) - AdTech OS (Atlas)
Extrai objetos do HubSpot via API REST v3 sem usar MCP, filtrando apenas
as propriedades necessarias e salvando incrementalmente em Parquet local.

Uso:
  C:\\Users\\user\\AppData\\Local\\anaconda3\\python.exe scripts\\hubspot_sync.py --object deals
  C:\\Users\\user\\AppData\\Local\\anaconda3\\python.exe scripts\\hubspot_sync.py --object contacts --props email,firstname,lifecyclestage
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

import pandas as pd
import requests

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
STATE_FILE = DATA_DIR / ".hubspot_sync_state.json"

DEFAULT_PROPS: Dict[str, List[str]] = {
    "deals": [
        "dealname",
        "amount",
        "dealstage",
        "pipeline",
        "closedate",
        "createdate",
        "hs_lastmodifieddate",
    ],
    "contacts": [
        "email",
        "firstname",
        "lastname",
        "lifecyclestage",
        "hs_lead_status",
        "createdate",
        "hs_lastmodifieddate",
    ],
    "companies": [
        "name",
        "domain",
        "industry",
        "city",
        "state",
        "createdate",
        "hs_lastmodifieddate",
    ],
}


def load_env_token() -> str:
    """Carrega HUBSPOT_TOKEN do ambiente ou do arquivo .env local."""
    token = os.getenv("HUBSPOT_TOKEN")
    if token:
        return token.strip()

    env_path = BASE_DIR / ".env"
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and line.startswith("HUBSPOT_TOKEN="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")

    raise RuntimeError(
        "HUBSPOT_TOKEN nao encontrado. Crie .env a partir de .env.example."
    )


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {}


def save_state(state: dict) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def fetch_incremental(
    token: str,
    object_type: str,
    properties: List[str],
    since_ms: Optional[int],
) -> List[dict]:
    """Busca apenas registros modificados desde since_ms com propriedades estritas."""
    url = f"https://api.hubapi.com/crm/v3/objects/{object_type}/search"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    filter_groups = []
    if since_ms is not None:
        filter_groups.append(
            {
                "filters": [
                    {
                        "propertyName": "hs_lastmodifieddate",
                        "operator": "GTE",
                        "value": str(since_ms),
                    }
                ]
            }
        )

    records: List[dict] = []
    after: Optional[str] = None

    while True:
        payload: dict = {
            "properties": properties,
            "limit": 100,
            "sorts": [{"propertyName": "hs_lastmodifieddate", "direction": "ASCENDING"}],
        }
        if filter_groups:
            payload["filterGroups"] = filter_groups
        if after:
            payload["after"] = after

        resp = requests.post(url, headers=headers, json=payload, timeout=30)
        if resp.status_code == 429:
            retry_after = int(resp.headers.get("Retry-After", "2"))
            time.sleep(retry_after)
            continue
        resp.raise_for_status()

        data = resp.json()
        for item in data.get("results", []):
            row = {"id": item["id"]}
            row.update(item.get("properties", {}))
            records.append(row)

        after = data.get("paging", {}).get("next", {}).get("after")
        if not after:
            break

    return records


def main() -> int:
    parser = argparse.ArgumentParser(description="HubSpot Incremental Sync (FinOps)")
    parser.add_argument(
        "--object",
        default="deals",
        choices=list(DEFAULT_PROPS.keys()),
        help="Objeto CRM do HubSpot (padrao: deals)",
    )
    parser.add_argument(
        "--props",
        default="",
        help="Lista separada por virgula de propriedades (sobrescreve padrao)",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Ignora checkpoint e faz carga completa",
    )
    args = parser.parse_args()

    try:
        token = load_env_token()
    except Exception as exc:
        print(json.dumps({"status": "ERROR", "detail": str(exc)}, ensure_ascii=False))
        return 1

    props = (
        [p.strip() for p in args.props.split(",") if p.strip()]
        if args.props
        else DEFAULT_PROPS[args.object]
    )
    if "hs_lastmodifieddate" not in props:
        props.append("hs_lastmodifieddate")

    state = load_state()
    since_ms = None if args.full else state.get(args.object)
    now_ms = int(datetime.now(timezone.utc).timestamp() * 1000)

    new_rows = fetch_incremental(token, args.object, props, since_ms)
    parquet_path = DATA_DIR / f"hubspot_{args.object}.parquet"
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if new_rows:
        df_new = pd.DataFrame(new_rows)
        if parquet_path.exists() and not args.full:
            df_old = pd.read_parquet(parquet_path)
            df_merged = pd.concat([df_old, df_new], ignore_index=True)
            df_merged = df_merged.drop_duplicates(subset=["id"], keep="last")
        else:
            df_merged = df_new
        df_merged.to_parquet(parquet_path, index=False)
        total_rows = len(df_merged)
    else:
        total_rows = len(pd.read_parquet(parquet_path)) if parquet_path.exists() else 0

    state[args.object] = now_ms
    save_state(state)

    summary = {
        "status": "OK",
        "object": args.object,
        "mode": "full" if args.full or since_ms is None else "incremental",
        "fetched_rows": len(new_rows),
        "total_parquet_rows": total_rows,
        "output_file": str(parquet_path.relative_to(BASE_DIR)),
        "duckdb_hint": f"SELECT COUNT(*) FROM '{parquet_path.as_posix()}';",
    }
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
