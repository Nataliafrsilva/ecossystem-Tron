---
name: prd-generator
description: Gera Product Requirement Documents (PRDs) formais, com evidências de discovery, escopo rigoroso e User Stories com critérios de aceite em Gherkin.
---

# Playbook: Geração de PRD Estruturado

Esta skill é responsável por formalizar a especificação de produto que guiará as equipes de design e engenharia.

## Regra de Bloqueio (Evidência Primeiro)
- **ATENÇÃO:** Se não houver dados de pesquisa em `context/` ou arquivos de desk research prévios comprovando a existência do problema, **interrompa a geração imediatamente**.
- Explique ao PM que a geração de PRD sem evidências viola os princípios do Product OS e sugira executar a skill `desk-research` primeiro.

## Diretrizes de Execução
1. **Contexto Obrigatório:** Consulte `context/business.md`, `context/personas.md` e `context/okrs.md`.
2. **User Stories:** Toda história deve conter critérios de aceite estruturados no formato Gherkin (`Dado / Quando / Então`), incluindo o cenário de sucesso e cenários de erro/exceção.
3. **Eventos de Analytics:** Mapeie os nomes dos eventos e propriedades que devem ser enviados para o analytics.
4. **Template de Saída:** Preencha `templates/06-prd-template.md`.
5. **Portão de Aprovação:** Apresente o PRD ao PM e sugira rodar a skill `red-team-prd` para auditar vulnerabilidades antes do fechamento.
