"""
HubSpot Local Export Ingestor (FinOps Edition) - AdTech OS (Atlas & Apolo)
Converte exports manuais/MCP do HubSpot (CSV, XLSX, JSON) em data/raw/
para Parquet local + gera data/weekly_snapshot.md compacto (< 30 linhas).
Custo de tokens na ingestao: ZERO.

Uso:
  C:\\Users\\user\\AppData\\Local\\anaconda3\\python.exe scripts\\ingest_hubspot_export.py
  C:\\Users\\user\\AppData\\Local\\anaconda3\\python.exe scripts\\ingest_hubspot_export.py --file data\\raw\\deals.csv
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUT_DIR = BASE_DIR / "data"
SNAPSHOT_PATH = OUT_DIR / "weekly_snapshot.md"


def load_file(path: Path) -> pd.DataFrame:
    ext = path.suffix.lower()
    if ext == ".csv":
        return pd.read_csv(path, low_memory=False)
    if ext in (".xlsx", ".xls"):
        return pd.read_excel(path)
    if ext == ".json":
        raw = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(raw, dict) and "results" in raw:
            raw = raw["results"]
        if isinstance(raw, list) and raw and isinstance(raw[0], dict) and "properties" in raw[0]:
            rows = []
            for item in raw:
                row = {"id": item.get("id")}
                row.update(item.get("properties", {}))
                rows.append(row)
            return pd.DataFrame(rows)
        return pd.DataFrame(raw)
    raise ValueError(f"Formato nao suportado: {ext}")


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [
        str(c).strip().lower().replace(" ", "_").replace("-", "_")
        for c in df.columns
    ]
    return df


def find_col(df: pd.DataFrame, candidates: list[str]) -> Optional[str]:
    for c in candidates:
        if c in df.columns:
            return c
    return None


def build_snapshot(df: pd.DataFrame, source_name: str, parquet_rel: str) -> str:
    stage_col = find_col(df, ["dealstage", "deal_stage", "etapa_do_negócio", "etapa_do_negocio", "stage", "lifecyclestage"])
    amount_col = find_col(df, ["amount", "valor", "valor_na_moeda_da_empresa", "value"])
    id_col = find_col(df, ["id", "record_id", "hs_object_id"])

    lines = [
        f"# Weekly HubSpot Snapshot ({datetime.now().strftime('%Y-%m-%d %H:%M')})",
        f"- **Fonte:** `{source_name}` | **Parquet:** `{parquet_rel}`",
        f"- **Total de registros:** {len(df):,} | **Colunas:** {len(df.columns)}",
    ]

    if id_col:
        lines.append(f"- **IDs unicos:** {df[id_col].nunique():,}")

    if amount_col:
        vals = pd.to_numeric(df[amount_col], errors="coerce")
        valid = vals.dropna()
        if not valid.empty:
            lines.append(
                f"- **Receita/Valor Total:** R$ {valid.sum():,.2f} | **Ticket Medio:** R$ {valid.mean():,.2f}"
            )

    if stage_col:
        lines.append("\n## Distribuicao por Etapa (Top 10)")
        lines.append("| Etapa | Qtd | % |")
        lines.append("| :--- | ---: | ---: |")
        counts = df[stage_col].fillna("(vazio)").value_counts().head(10)
        total = len(df) or 1
        for stage, cnt in counts.items():
            lines.append(f"| {stage} | {cnt:,} | {(cnt / total) * 100:.1f}% |")

    lines.append(
        f"\n> Query DuckDB: `SELECT * FROM '{parquet_rel}' LIMIT 10;`"
    )
    return "\n".join(lines) + "\n"


def process_file(path: Path) -> dict:
    df = normalize_columns(load_file(path))
    id_col = find_col(df, ["id", "record_id", "hs_object_id"])
    if id_col:
        df = df.drop_duplicates(subset=[id_col], keep="last")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stem = path.stem.lower().replace(" ", "_")
    parquet_path = OUT_DIR / f"{stem}.parquet"

    # Converte colunas mistas object para string para evitar erro do pyarrow
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).replace({"nan": None, "None": None})

    df.to_parquet(parquet_path, index=False)

    parquet_rel = str(parquet_path.relative_to(BASE_DIR)).replace("\\", "/")
    snapshot_md = build_snapshot(df, path.name, parquet_rel)
    SNAPSHOT_PATH.write_text(snapshot_md, encoding="utf-8")

    return {
        "status": "OK",
        "source": path.name,
        "rows": len(df),
        "parquet": parquet_rel,
        "snapshot": str(SNAPSHOT_PATH.relative_to(BASE_DIR)).replace("\\", "/"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="HubSpot Export -> Parquet + Snapshot")
    parser.add_argument("--file", default="", help="Arquivo especifico (opcional)")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if args.file:
        target = Path(args.file)
        if not target.exists():
            print(json.dumps({"status": "ERROR", "detail": f"Nao encontrado: {args.file}"}))
            return 1
        files = [target]
    else:
        files = sorted(
            [p for p in RAW_DIR.iterdir() if p.is_file() and p.suffix.lower() in (".csv", ".xlsx", ".xls", ".json")],
            key=lambda p: p.stat().st_mtime,
        )

    if not files:
        print(json.dumps({
            "status": "EMPTY",
            "detail": f"Coloque arquivos .csv, .xlsx ou .json em {RAW_DIR}",
        }, ensure_ascii=False))
        return 0

    results = [process_file(files[-1])]  # Processa o export mais recente por padrao
    print(json.dumps(results[0], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
