# Panteão OS — Multi-Agent Orchestration & Token FinOps Architecture

Arquitetura modular de **7 Agentes Especialistas**, **16 Skills de Product OS** e **Scripts Determinísticos Locais** projetada para alta produtividade com redução de até **95% no consumo de tokens**.

## Estrutura do Repositório

* **`panteao-os/`**: Plugin completo com governança global (`rules/AGENTS.md`), os 7 agentes especialistas (`agente-gaia`, `agente-atena`, `agente-hefesto`, `agente-dedalo`, `agente-atlas`, `agente-apolo`, `agente-hermes`) e 16 skills sob demanda (*lazy loading*).
* **`scripts/`**: Motor local-first em Python + DuckDB CLI para evitar ingestão de dados brutos em prompts:
  * `ingest_hubspot_export.py` & `hubspot_sync.py`: Ingestão incremental para `.parquet` + resumo compacto.
  * `data_engine.py`: Sumarização tabular local.
  * `finops_auditor.py`: Auditoria semanal de tamanho de arquivos e higiene de janela.
  * `orchestrator.py`: Esteira intersetorial em 5 fases.
  * `sync_and_push.ps1`: Automação Git segura em 1 comando.
* **`ecosystem_tron.html`**: Mapa visual interativo estilo TRON da topologia neural, skills e fluxos FinOps.
