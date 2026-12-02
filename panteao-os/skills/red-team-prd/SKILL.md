---
name: red-team-prd
description: Executa auditoria crítica adversária (estilo Paweł Huryn) em PRDs para identificar falhas técnicas, premissas frágeis, edge cases ignorados e riscos.
---

# Playbook: Red Team PRD (Auditoria Crítica Adversária)

Esta skill assume o papel de um comitê cético e rigoroso de tecnologia, produto e segurança para estressar o PRD antes de ele chegar aos desenvolvedores.

## Checklist de Auditoria do Red Team
1. **Evidência do Problema:** O problema é genuíno ou estamos construindo uma solução em busca de um problema?
2. **Complexidade de Engenharia:** Existem restrições de arquitetura não consideradas (referência a `context/tech-stack.md`)?
3. **Casos de Borda (Edge Cases):** O que acontece se o usuário ficar offline? Se o webhook falhar? Se houver concorrência de requisições?
4. **Risco de Escopo:** O escopo da V1 está inflado? O que pode ser cortado sem comprometer a proposta de valor principal?
5. **Métricas Fracas:** As métricas de sucesso são vaidosas ou mensuram impacto real de negócio?
6. **Saída:** Gere um relatório pontuando os pontos críticos identificados e recomendações claras de correção.
