# Code Index

Atualize este arquivo sempre que adicionar, mover, renomear ou remover arquivos de código. Consulte-o antes de pesquisar o código.

> **Status após TASK-011 (2026-12-04):** domínio implementado e coberto por testes; CI do backend ativa com check obrigatório; governança do repositório em configuração; API, persistência, adaptadores e cliente ainda não existem. Linhas marcadas como "Planejado" não devem ser tratadas como código existente.

## Backend implementado

| Module | Path | Purpose | Key symbols | Status |
|---|---|---|---|---|
| Backend package | `backend/src/agent_monitor/__init__.py` | Versão do pacote | `__version__` | Implementado |
| Domain errors | `backend/src/agent_monitor/domain/errors.py` | Exceções de regras de negócio | `DomainError`, `InvalidStateTransition`, `InvalidApprovalRequest`, `ApprovalExpired`, `ConflictingDecision` | Implementado |
| Domain UTC | `backend/src/agent_monitor/domain/utc.py` | Normalização e relógio UTC | `require_utc()`, `utc_now()` | Implementado |
| Domain agents | `backend/src/agent_monitor/domain/agents/models.py` | Agentes e capacidades | `Agent`, `AgentKind`, `AgentCapabilities` | Implementado |
| Domain sessions | `backend/src/agent_monitor/domain/sessions/models.py` | Sessões e transições de estado | `Session`, `SessionStatus` | Implementado |
| Domain events | `backend/src/agent_monitor/domain/events/models.py` | Eventos imutáveis de domínio | `DomainEvent`, `EventType` | Implementado |
| Domain approvals | `backend/src/agent_monitor/domain/approvals/models.py` | Ciclo de aprovação fail-closed | `Approval`, `ApprovalStatus`, `Decision`, `DeliveryStatus` | Implementado |
| Backend config | `backend/pyproject.toml` | Projeto Python 3.13 + uv + pytest | — | Implementado |
| Backend docs | `backend/README.md` | Comandos de setup e testes | — | Implementado |
| Approval tests | `backend/tests/test_approval_lifecycle.py` | Transições, idempotência, expiração e entrega | 18 testes | Implementado |
| Concurrency tests | `backend/tests/test_approval_concurrency.py` | Decisões concorrentes e idempotência | 2 testes | Implementado |
| Session tests | `backend/tests/test_sessions.py` | Transições de sessão | 5 testes | Implementado |
| Agent/event tests | `backend/tests/test_agents_events.py` | Invariantes de agentes e eventos | 4 testes | Implementado |
| Test fixtures | `backend/tests/conftest.py` | Fixtures compartilhadas | `t0`, `approval_factory` | Implementado |

## Infraestrutura implementada

| Module | Path | Purpose | Key symbols | Status |
|---|---|---|---|---|
| Backend CI | `.github/workflows/backend-ci.yml` | Workflow GitHub Actions: instala dependências travadas e executa pytest | job `Backend tests` | Implementado |
| PR template | `.github/pull_request_template.md` | Checklist de PR, incluindo documentação, testes, segredos e custo | — | Implementado |
| Issue forms | `.github/ISSUE_TEMPLATE/` | Formulários de bug e feature request | `bug_report.yml`, `feature_request.yml`, `config.yml` | Implementado |
| Dependabot | `.github/dependabot.yml` | Atualizações semanais para GitHub Actions e `uv` | `github-actions`, `uv` | Implementado |
| Security policy | `SECURITY.md` | Canal privado para relatar vulnerabilidades | — | Implementado |

## Planejado

| Module | Path | Purpose | Key symbols | Status |
|---|---|---|---|---|
| Application | `backend/src/agent_monitor/application/` | Casos de uso e orquestração | A definir | Planejado |
| Infrastructure | `backend/src/agent_monitor/infrastructure/` | Persistência SQLite e implementações técnicas | A definir | Planejado |
| API | `backend/src/agent_monitor/api/` | REST e WebSocket | A definir | Planejado |
| Client | `client/lib/` | Cliente Flutter Web (MVP); alvo Android pós-MVP | A definir | Planejado |
| Client tests | `client/test/` | Testes do cliente Flutter | A definir | Planejado |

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
| Features | `docs/features/` | Core Server, CI, governança, integrações, cliente web MVP e mobile pós-MVP. |
| Integrações | `docs/integrations/` | Estratégia e pesquisa de cada agente. |
| ADRs | `docs/decisions/` | Decisões arquiteturais aceitas (0001–0009). |
