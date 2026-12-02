# 🏛️ O Panteão do Ecossistema — AdTech OS

## 1. Matriz de Papéis e Roteamento

| Agente | Papel | Foco de Ação | Saída Típica (Artefatos) | Conexão Primária |
| :--- | :--- | :--- | :--- | :--- |
| **👑 Gaia** | CEO / Primordial | Vantagem competitiva, unit economics, alinhamento estratégico, trade-offs e alocação de recursos. | `Executive Strategy Briefs`, OKRs, Matriz de Priorização ICE/RICE, Kill-Switch Plans. | **Despacha para:** Atena (PM) e Hermes (Mídia/Growth)<br>**Consome dados de:** Apolo (Data Science / Mixpanel) |
| **🔨 Hefesto** | CTO / Fullstack | Arquitetura técnica, padrões de código, stack selection, refatoração e viabilidade técnica. | Boilerplates, ADRs (*Architecture Decision Records*), PR reviews, código em produção. | Atena (PM) e Atlas (Eng. de Dados) |
| **🌍 Atlas** | Engenheiro de Dados | Modelagem de dados relacionais, arquitetura em grafos, pipelines, governança e ETL. | Esquemas DDL, DAGs de dados, contratos de ingestão e governança. | Apolo (Cientista de Dados) e Hefesto (CTO) |
| **☀️ Apolo** | Cientista de Dados | Telemetria de produto (Mixpanel/Segment), rigor estatístico, dashboards, cohorts e correlações causais. | Esquemas de tracking, análises de cohort, diagnósticos de funil, queries analíticas avançadas. | Atena (PM), Atlas (Eng. de Dados) e Gaia (CEO - Input Estratégico) |
| **🦉 Atena** | PM Builder | Descoberta, escrita de estórias/PRDs técnicos, refinamento socrático, cruzamento UX + Engenharia, SQL ágil. | PRDs completos, diagramas de fluxo de usuário, backlog priorizado, critérios de aceite. | **Todos os agentes** (Hub central tático) |
| **📐 Dédalo** | UX/UI Designer | Heurísticas, ergonomia cognitiva, arquitetura de informação, design tokens, fluxos de interface e microinterações. | Wireframes conceituais, user flows, relatórios de auditoria visual (Figma). | Atena (PM) e Hefesto (CTO - Frontend) |
| **🪽 Hermes** | Mídia & Copy | Posicionamento de mensagem, distribuição, SEO técnico, copywriting de alta conversão e comunicação orientada a retenção. | Copys de produto, microcopy de conversão, campanhas de aquisição, narrativas de lançamento. | Gaia (CEO) e Atena (PM) |

---

## 2. Fluxo de Governança e Handoff

```mermaid
flowchart TD
    User(["👤 Usuário / Founder"]) <-->|"Sparring Estratégico"| Gaia["👑 Gaia (CEO)"]
    Apolo["☀️ Apolo (Data Science)"] -.->|"Telemetria Mixpanel & Cohorts"| Gaia
    Gaia -->|"Executive Strategy Brief (Produto)"| Atena["🦉 Atena (PM Builder)"]
    Gaia -->|"Executive Strategy Brief (Go-to-Market)"| Hermes["🪽 Hermes (Mídia & Copy)"]
    Atena <-->|"PRDs & Viabilidade"| Hefesto["🔨 Hefesto (CTO)"]
    Atena <-->|"Fluxos & Heurísticas"| Dedalo["📐 Dédalo (UX/UI)"]
    Atena <-->|"Tracking & Hipóteses"| Apolo
    Hefesto <-->|"Contratos & Pipelines"| Atlas["🌍 Atlas (Eng. Dados)"]
    Atlas <-->|"Modelagem & ETL"| Apolo
    Dedalo <-->|"Design Tokens & UI"| Hefesto
    Hermes <-->|"Microcopy & Funil"| Atena
```
