---
name: spec-driven
description: Converte PRDs aprovados em especificações técnicas de engenharia (estilo Superpowers) detalhando contratos de API, schemas e planos de teste pré-código.
---

# Playbook: Especificação Técnica Pré-Código (Spec-Driven)

Esta skill cria a ponte entre a visão de produto do PRD e o trabalho prático de engenharia de software, garantindo que tudo seja especificado antes de qualquer linha de código.

## Diretrizes de Execução
1. **Contratos de API:** Defina métodos HTTP, rotas, payloads de requisição e respostas com status codes esperados.
2. **Modelo de Dados:** Descreva tabelas, campos, chaves primárias/estrangeiras e tipos de dados necessários.
3. **Fluxos de Erro & Resiliência:** Especifique timeouts, políticas de retry e mensagens de erro padronizadas.
4. **Template de Saída:** Utilize `templates/07-spec-driven.md`.
5. **Portão de Aprovação:** Submeta à validação técnica do PM/Tech Lead antes de autorizar codificação ou protótipos funcionais.
