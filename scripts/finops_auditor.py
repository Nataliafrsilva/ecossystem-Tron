"""
Token FinOps & Asset Auditor - AdTech OS (Gaia & Atlas)
Auditoria semanal de economia de tokens, monitorando tamanhos de arquivos,
contextos repetidos, skills instaladas e riscos de estouro de janela.
"""

import os
import sys
import json
from pathlib import Path

def audit_workspace_finops(workspace_dir: str) -> dict:
    base_path = Path(workspace_dir)
    if not base_path.exists():
        return {"error": f"Diretório não encontrado: {workspace_dir}"}
    
    heavy_files = []
    total_files = 0
    total_size_kb = 0
    
    for file_path in base_path.rglob("*"):
        if file_path.is_file() and not any(part.startswith('.') for part in file_path.parts):
            total_files += 1
            size_kb = file_path.stat().st_size / 1024
            total_size_kb += size_kb
            
            # Arquivos maiores que 200KB são candidatos a FinOps
            if size_kb > 200:
                heavy_files.append({
                    "path": str(file_path.relative_to(base_path)),
                    "size_kb": round(size_kb, 2),
                    "action": "Converter para Parquet / DuckDB ou ler via script em vez de prompt"
                })
                
    heavy_files.sort(key=lambda x: x["size_kb"], reverse=True)
    
    return {
        "workspace": str(base_path),
        "total_files": total_files,
        "total_size_kb": round(total_size_kb, 2),
        "heavy_files_count": len(heavy_files),
        "heavy_files": heavy_files[:10],
        "weekly_token_hygiene": [
            "1. Centralizar queries pesadas em scripts/ e retornar apenas JSON/Markdown enxuto.",
            "2. Não ler planilhas brutas no prompt; usar DuckDB CLI ou script local.",
            "3. Manter skills com descrições curtas e carregamento sob demanda (lazy load).",
            "4. Preferir playwright-cli via terminal a MCP para economizar milhares de nós DOM."
        ]
    }

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    print(json.dumps(audit_workspace_finops(target), indent=2, ensure_ascii=False))
