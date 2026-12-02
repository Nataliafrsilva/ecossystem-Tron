---
name: pre-mortem
description: Conduz sessão de Pre-Mortem para simular falhas catastróficas antes do lançamento de um produto ou feature crítica. Use antes de iniciar o desenvolvimento ou antes do rollout em produção.
---

# Playbook: Pre-Mortem (Simulação Preventiva de Falhas)

O Pre-Mortem é um exercício estratégico que assume que o projeto já foi lançado e fracassou completamente. O objetivo é mapear todas as razões possíveis para esse fracasso antes de escrever a primeira linha de código ou abrir para os usuários.

---

## 1. O Cenário Hipotético
*"Estamos a 6 meses no futuro. O lançamento da funcionalidade foi um desastre total: métricas despencaram, clientes reclamaram, a engenharia sofreu com instabilidade e o ROI foi negativo. O que exatamente deu errado?"*

---

## 2. Categorias de Análise
1. **Adoção & Usabilidade:** Usuários não entenderam a proposta, acharam o fluxo confuso ou abandonaram na primeira tela.
2. **Falhas Técnicas & Escalabilidade:** Latência alta, quebra de contratos de API, erros de concorrência ou falhas de integração.
3. **Alinhamento & GTM:** Vendas não soube posicionar, suporte foi sobrecarregado ou stakeholders foram pegos de surpresa.
4. **Fraude & Abuso:** Exploração de brechas de crédito, campanhas maliciosas ou vazamento de dados.

---

## 3. Plano de Mitigação Preventiva
Para as 3 falhas mais graves identificadas:
- Definir ação imediata para prevenir antes do lançamento.
- Estabelecer gatilhos de alerta precoce no monitoramento de telemetria.
