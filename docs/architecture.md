# Architecture — Agent Monitor

- **Status:** Baseline proposta/aprovada para o MVP; decisões novas exigem ADR.
- **Style:** Modular monolith.
- **Principle:** o domínio não depende de frameworks, banco ou protocolos de agentes.

## 1. Contexto

O sistema precisa integrar ferramentas heterogêneas, acompanhar sessões e encaminhar decisões humanas. A integração específica deve ficar isolada do núcleo.

## 2. Componentes

- **Adapters:** convertem eventos e solicitações de cada ferramenta para contratos internos e entregam decisões de volta.
- **Domain:** entidades, estados e invariantes.
- **Application:** casos de uso e orquestração.
- **Infrastructure:** SQLite, relógio, identificadores e implementações técnicas.
- **API:** REST e WebSocket autenticados.
- **Web Client:** cliente Flutter Web do MVP; não é fonte de verdade. O cliente Android é pós-MVP e reutiliza o mesmo código Flutter quando viável (ADR-0007).

## 3. Dependências

As dependências apontam para dentro: API/adapters chamam casos de uso; casos de uso dependem de contratos do domínio; infraestrutura implementa portas necessárias. O domínio não importa FastAPI, SQLAlchemy/ORM, Flutter ou SDK de agente.

## 4. Fluxo de aprovação

```mermaid
sequenceDiagram
    participant Agent
    participant Adapter
    participant Core
    participant DB
    participant Client as Web Client

    Agent->>Adapter: solicita operação
    Adapter->>Core: criar solicitação
    Core->>DB: persistir pending
    Core-->>Adapter: identificador + resultado de espera
    Core->>Client: approval.created
    Client->>Core: decisão REST
    Core->>DB: transação de decisão
    Core-->>Adapter: decisão disponível
    Adapter->>Agent: resposta no protocolo original
```

O desenho lógico acima não determina que todo adapter use polling ou o mesmo mecanismo de espera. Cada adapter implementa seu próprio contrato técnico.

## 5. Estado e observabilidade

Separar:
- estado funcional reportado da sessão;
- conectividade do adaptador;
- horário da última atividade;
- estado da solicitação;
- estado de entrega da decisão.

Não inferir `completed` apenas por ausência de eventos. Ausência de heartbeat/evento pode levar a `unknown` após uma política documentada.

## 6. Limites

- Um processo backend no MVP.
- SQLite local.
- Sem broker.
- Sem serviços cloud.
- Sem execução de comandos pelo cliente web.
- Sem aprovação automática.

## 7. Diagramas

```mermaid
flowchart TB
    subgraph Integrations
      A1[Claude Adapter]
      A2[Codex Adapter]
      A3[Gemini Adapter]
      A4[Cursor Adapter]
      A5[Copilot Adapter]
    end
    subgraph Backend
      API[REST API]
      WS[WebSocket]
      APP[Application Use Cases]
      DOM[Domain]
      INF[Infrastructure]
      DB[(SQLite)]
    end
    WEB[Flutter Web MVP]
    A1 --> APP
    A2 --> APP
    A3 --> APP
    A4 --> APP
    A5 --> APP
    API --> APP
    WS --> APP
    APP --> DOM
    APP --> INF
    INF --> DB
    WS <--> WEB
    WEB --> API
```
