---
name: experimentation
description: Playbook A/B/n: hipóteses socráticas, Test Design no Notion, setup VWO+Mixpanel, comunicação Slack e relatório de aprendizados.
---

# Playbook de Experimentação de Ponta a Ponta (Product OS)

Este playbook guia o ciclo de vida completo de qualquer experimento A/B/n no ecossistema do produto, garantindo rigor de discovery, embasamento factual, governança técnica, sincronização no Notion e comunicação clara e acessível para todo o time.

---

## Fases do Ciclo de Experimentação

```mermaid
flowchart TD
    A[1. Desafio Socrático & Dados] --> B[2. Test Design Document<br/>Validação PM ➔ Publicação no Notion]
    B --> C[3. Setup Técnico VWO + Mixpanel<br/>Injeção, Goals & QA]
    C --> D[4. Slack Kick-off<br/>Apenas após teste estar no ar]
    D --> E[5. Análise de Resultados & Aprendizados<br/>Validação PM ➔ Criação no Notion linkado ao Test Design]
    E --> F[6. Slack Results & Rollout<br/>Linguagem acessível e não técnica]
```

---

## Fase 1: Desafio Socrático & Embate de Dados (Discovery Crítico)

**Regra de Ouro:** O assistente **nunca** começa pela implementação técnica sem antes atuar como um *Growth / Product Partner* crítico, desafiando a premissa e exigindo embasamento factual.

Quando o PM trouxer uma ideia de teste, faça as **4 Perguntas Críticas**:
1. **O Problema Real:** *Qual é o comportamento atual do usuário que estamos tentando mudar, e para quem exatamente?*
2. **Os Dados Prévios:** *Quais dados quantitativos (funis no Mixpanel, mapas de calor no Clarity) ou qualitativos (pesquisas, entrevistas, suporte) sustentam que isso é um problema ou oportunidade real?*
3. **A Mecânica de Comportamento:** *Por que acreditamos que a mudança proposta vai alterar a percepção e ação do usuário?*
4. **Impacto de Negócio:** *Qual é o KPI de primeira ordem (conversão imediata, taxa de clique, avanço de etapa) e de segunda ordem (receita, ticket médio, retenção) que esperamos mover?*

> 🛑 **Portão de Aprovação:** Somente avance para o planejamento quando as respostas a essas 4 perguntas estiverem claras e fundamentadas em dados.

---

## Fase 2: Elaboração do Test Design Document & Publicação no Notion

Uma vez validada a premissa, estruture o documento oficial utilizando o modelo `templates/09-test-design.md`:

1. **Hipótese Estruturada:**
   * **Nós acreditamos que:** [Premissa central de negócio ou comportamento do usuário]
   * **Para verificar isso, nós iremos:** [O experimento prático a ser executado]
   * **E mediremos:** [A métrica objetiva de avaliação]
   * **Estaremos certos se:** [O limiar ou critério de sucesso esperado]
2. **Definição das Variantes:** Descrição objetiva do Controle (baseline) e de cada Variação (mudanças de layout, copy, fluxo ou lógica).
3. **Arquitetura de Métricas:**
   * **Primary Metric:** A métrica principal que define o sucesso da mudança proposta.
   * **Breakdown:** Segmentação analítica para compreender a distribuição das ações do usuário.
   * **Guardrail Metrics:** Métricas de negócio do funil downstream para assegurar que a melhoria em uma etapa não prejudique as etapas seguintes.
4. **Dimensionamento Estatístico:**
   * Dimensionar tamanho amostral, poder estatístico e tempo mínimo de teste (recomendado mínimo de 14 dias para cobrir sazonalidade semanal).

> 📌 **Governança Notion:** Este documento é gerado localmente em Markdown para revisão. **Após a validação explícita do PM**, o documento deve ser publicado no **Notion** na área de experimentos da equipe.

---

## Fase 3: Setup Técnico & Governança (VWO + Mixpanel)

Aplique as diretrizes técnicas documentadas em `context/experimentation.md`:
1. **Disparo de Exposição:** Injetar no Controle e nas Variações o código defensivo com polling chamando `window.__adtech_osTracker.getInstance().track('$experiment_started', ...)`.
2. **Padrão de Propriedades:** `Experiment name`, `Variant name`, `Experiment ID`, `Variant ID`.
3. **VWO Goal:** Configurar o objetivo de conversão adequado ao experimento (clique em elemento/seletor, visita de URL, submissão de formulário ou evento customizado).
4. **Mixpanel Experiments:** Criar o relatório de análise atrelando a chave do experimento, variante de controle, métrica primária, segmentações e guardrails.
5. **QA pré-lançamento:** Validar a chegada dos eventos no stream de dados antes de ativar a campanha.

---

## Fase 4: Minuta de Comunicação para o Slack (Kick-off)

> ⚠️ **Atenção à Ordem:** A mensagem de divulgação no Slack para o time **só é gerada e enviada após o experimento estar efetivamente publicado e rodando em produção (no ar).**

Gere para o PM a mensagem para o canal do time (`#growth-experiments` ou `#produto-eng`), usando comunicação clara e objetiva:
* Título com emoji chamativo (`🚀 *Novo Experimento no Ar: [Nome]*`)
* Hipótese resumida e contexto do teste
* O que mudou (o que os usuários do grupo de teste verão de diferente)
* Métrica de Sucesso e o que estamos monitorando para proteger o negócio
* Duração prevista e percentual de usuários no teste
* Links diretos para os relatórios

---

## Fase 5: Análise de Resultados & Documento de Conclusão

Quando o teste atingir o tamanho amostral planejado e a duração mínima:
1. **Coleta de Dados:** Extrair os números consolidados do Mixpanel Experiments e do VWO.
2. **Geração do Documento:** Criar o relatório a partir do template `templates/10-experiment-results.md`.
3. **Análise de Negócio & Guardrails:** Verificar se houve ganhos consistentes e se as outras etapas do produto se mantiveram saudáveis.
4. **Extração de Insights Comportamentais:** Documentar o que o teste revelou sobre a mentalidade e necessidades dos usuários.
5. **Decisão Oficial de Produto:**
   * **🏆 Rollout 100%:** A versão testada venceu e o produto deve adotar a mudança de forma definitiva na base de código.
   * **⚖️ Iterar:** Resultados trouxeram novas perguntas que justificam um teste complementar refinado.
   * **❌ Rollback / Descarte:** A versão testada não superou a original; mantém-se a experiência original.

> 📌 **Governança Notion:** Após a revisão e validação explícita do PM, este documento de resultados **deve ser criado no Notion e vinculado/linkado diretamente à página do Test Design original do experimento**.

---

## Fase 6: Minuta de Comunicação para o Slack (Resultados)

Gere a mensagem de encerramento para o Slack utilizando **linguagem acessível, direta e não excessivamente técnica** (evite termos como "lift relativo", "p-value", "intervalo de confiança"):
* Veredito claro e compreensível para qualquer área da empresa (🏆 Venceu / ⚖️ Empatou / ❌ Não superou o original)
* Números de forma simples: percentual de melhora da versão nova em relação à atual, confirmação de que nenhuma outra métrica foi prejudicada.
* O principal aprendizado sobre os clientes.
* Próximos passos práticos (ex: inclusão no desenvolvimento da Engenharia para virar código definitivo).
