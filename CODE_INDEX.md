# Code Index

Atualize este arquivo sempre que adicionar, mover, renomear ou remover arquivos de código. Consulte-o antes de pesquisar o código.

> **Status após TASK-001 (2026-12-04):** nenhum código-fonte, teste ou arquivo de dependência foi criado. Todas as linhas abaixo são estrutura planejada. Não trate um caminho como existente sem verificar o repositório.

| Module | Path | Purpose | Key symbols | Status |
|---|---|---|---|---|
| Backend entrypoint | `backend/src/agent_monitor/main.py` | Inicialização da aplicação | A definir | Planejado |
| Domain agents | `backend/src/agent_monitor/domain/agents/` | Entidades e regras de agentes | A definir | Planejado |
| Domain sessions | `backend/src/agent_monitor/domain/sessions/` | Sessões e estados | A definir | Planejado |
| Domain approvals | `backend/src/agent_monitor/domain/approvals/` | Ciclo de aprovação | A definir | Planejado |
| Domain events | `backend/src/agent_monitor/domain/events/` | Eventos de domínio | A definir | Planejado |
| Application | `backend/src/agent_monitor/application/` | Casos de uso | A definir | Planejado |
| Infrastructure | `backend/src/agent_monitor/infrastructure/` | Persistência e adaptadores | A definir | Planejado |
| API | `backend/src/agent_monitor/api/` | REST e WebSocket | A definir | Planejado |
| Client | `client/lib/` | Cliente Flutter Web (MVP); alvo Android pós-MVP | A definir | Planejado |
| Tests | `backend/tests/`, `client/test/` | Testes automatizados | A definir | Planejado |

Nenhum caminho acima deve ser considerado implementado até existir no repositório.

## Documentação de apoio (não é código)

| Documento | Caminho | Uso |
|---|---|---|
| Regras de desenvolvimento | `RECIPE.md` | Regras obrigatórias de ADRs, tarefas, diagramas, testes e Git. |
| Instruções do projeto | `AGENTS.md` | Contexto do produto, stack e restrições específicas. |
| Requisitos | `requirements.md` | Requisitos funcionais, não funcionais, estados e critérios de aceite. |
| Roadmap | `ROADMAP.md` | Fases e ordem de entrega. |
| Handoff | `CONTEXT.md` | Estado atual, ambiente verificado, tarefas, riscos e próximos passos. |
| Arquitetura | `docs/architecture.md` | Componentes, dependências e fluxo de aprovação. |
| Contrato da API | `docs/api-contract.md` | Endpoints REST, WebSocket e semântica de erros. |
| Segurança | `docs/security.md` | Modelo de ameaças, pareamento, autenticação e integridade. |
| Features | `docs/features/` | Especificações de Core Server, integrações, cliente web MVP e mobile pós-MVP. |
| Integrações | `docs/integrations/` | Estratégia e pesquisa de cada agente. |
| ADRs | `docs/decisions/` | Decisões arquiteturais aceitas (0001–0007). |
