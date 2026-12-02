---
name: prioritization-frameworks
description: Guia de priorização de problemas e oportunidades com fórmulas RICE, ICE, Matriz Valor vs Esforço, MoSCoW e Kano Model. Use ao priorizar backlog, comparar iniciativas ou justificar escolhas estratégicas.
---

# Playbook: Frameworks de Priorização de Produto

Este playbook orienta a escolha e aplicação prática de métodos quantitativos e qualitativos para priorizar oportunidades, problemas e iniciativas de produto.

## Princípio Fundamental
**Nunca priorize soluções isoladas. Priorize problemas e oportunidades com base em valor para o cliente e impacto no negócio.**

---

## 1. Métodos Recomendados

### A. RICE (Ideal para Médias e Grandes Iniciativas)
Fórmula: **Score RICE = (Reach × Impact × Confidence) / Effort**
- **Reach (Alcance):** Quantos clientes/usuários serão impactados em um período (ex: por trimestre ou mês).
- **Impact (Impacto):** Grau de valor gerado por usuário (0.25 = Mínimo, 0.5 = Baixo, 1 = Médio, 2 = Alto, 3 = Massivo).
- **Confidence (Confiança):** Grau de certeza baseado em dados reais (50% = Baixa/Premissa, 80% = Média/Benchmarking, 100% = Alta/Dados de Uso).
- **Effort (Esforço):** Custo de engenharia e design estimado em pessoas-mês ou semanas de sprint.

### B. ICE (Ideal para Testes Rápidos e Growth)
Fórmula: **Score ICE = Impact × Confidence × Ease** (Escala de 1 a 10 para cada pilar).
- **Impact (Impacto):** Potencial de alavancar a métrica-chave.
- **Confidence (Confiança):** Nível de evidência prévia (Mixpanel, entrevistas, analytics).
- **Ease (Facilidade):** Quão rápido e simples é colocar o experimento no ar.

### C. Matriz Valor vs Esforço (Triage Visual 2x2)
- **Ganhos Rápidos (Quick Wins):** Alto Valor, Baixo Esforço -> *Fazer imediatamente.*
- **Apostas Estratégicas:** Alto Valor, Alto Esforço -> *Planejar com PRD detalhado.*
- **Preenchimentos (Fill-ins):** Baixo Valor, Baixo Esforço -> *Fazer quando houver sobra de capacidade.*
- **Armadilhas (Money Pits):** Baixo Valor, Alto Esforço -> *Descartar ou despriorizar radicalmente.*

---

## 2. Passo a Passo de Execução
1. **Defina o Objetivo:** Vincule a priorização diretamente a um OKR ativo (`context/okrs.md`).
2. **Tabule as Opções:** Liste os problemas ou oportunidades levantados na Árvore de Oportunidades.
3. **Colete Evidências:** Utilize dados de métricas (Mixpanel) para justificar o Alcance e a Confiança.
4. **Calcule a Pontuação:** Gere uma tabela comparativa com ranking transparente.
5. **Apresentação Crítica:** Aponte distorções (ex: projetos inflados por opiniões sem dados de suporte).
