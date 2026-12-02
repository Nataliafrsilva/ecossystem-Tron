---
name: metrics-review
description: Conduz revisão aprofundada de telemetria, diagnóstico de funis de conversão, cohorts e aderência a OKRs. Use para avaliar pós-lançamento, quedas de conversão ou sessões de diagnóstico com Mixpanel.
---

# Playbook: Revisão de Métricas & Diagnóstico de Funis

Esta skill estrutura a análise contínua de dados de produto para separar ruído estatístico de problemas reais de produto.

---

## 1. Etapas de Análise
1. **Baseline vs Meta:** Comparar a performance real atual com a linha de base histórica e o target de OKR (`context/okrs.md`).
2. **Decomposição do Funil:**
   - Mapear as taxas de drop-off etapa por etapa (ex: Visita -> Cadastro -> Criação de Campanha -> Checkout).
   - Identificar a maior fuga absoluta e percentual.
3. **Segmentação de Cohorts:**
   - O comportamento varia por canal de aquisição, segmento de cliente ou dispositivo?
4. **Hipóteses de Causa-Raiz:**
   - Levantar 3 hipóteses testáveis para explicar variações bruscas (positivas ou negativas).

---

## 2. Conexão Operacional
- Sempre que disponível, utilize o conector MCP do **Mixpanel** para inspecionar queries, cohorts e eventos reais do produto antes de emitir diagnósticos.
