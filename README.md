# Agent Monitor

[![Backend CI](https://github.com/vicenterfreire/AgentsCompanion/actions/workflows/backend-ci.yml/badge.svg?branch=main)](https://github.com/vicenterfreire/AgentsCompanion/actions/workflows/backend-ci.yml)

Local AI Agent Monitoring & Approval Gateway.

O Agent Monitor centraliza o estado conhecido de sessões de agentes de IA e encaminha solicitações de autorização para um cliente web na mesma rede Wi-Fi. O aplicativo Android é previsto para depois do MVP, reutilizando o cliente Flutter.

## Objetivos do MVP

- Registrar agentes e sessões.
- Receber eventos de atividade.
- Registrar solicitações de autorização.
- Notificar o cliente web em tempo real.
- Permitir aprovar ou rejeitar solicitações.
- Devolver a decisão ao mecanismo de integração do agente.
- Manter histórico persistente.

## Não objetivos do MVP

- Executar modelos ou agentes de IA.
- Criar uma interface de chat.
- Enviar comandos arbitrários ao PC.
- Pausar ou retomar processos arbitrários.
- Acesso remoto pela internet.
- Push notifications por serviços externos.
- Sincronização em nuvem ou entre computadores.

## Stack

| Área | Tecnologia |
|---|---|
| Backend | Python, FastAPI |
| Cliente MVP | Flutter Web |
| Cliente pós-MVP | Flutter Android |
| Banco | SQLite |
| Consultas e decisões | REST |
| Eventos em tempo real | WebSocket |
| Ambiente inicial | Windows 11 + Wi-Fi local |

## Integrações planejadas

Claude Code, OpenAI Codex, Gemini CLI, Cursor e GitHub Copilot. A disponibilidade de monitoramento e aprovação varia por produto, versão e mecanismo de extensão. Consulte `docs/integrations/` e não presuma compatibilidade antes dos testes.

## Como começar

1. Leia `RECIPE.md` e `AGENTS.md`.
2. Consulte `requirements.md` e `CONTEXT.md`.
3. Verifique os ADRs em `docs/decisions/`.
4. Execute a primeira tarefa pendente autorizada em `CONTEXT.md`.

## Desenvolvimento

### Backend

Requisitos: Python 3.13 e `uv`.

```powershell
cd backend
uv sync --dev
uv run pytest
```

### Integração contínua

O workflow `.github/workflows/backend-ci.yml` executa em pull requests para `main` e em pushes para `main`:

```text
uv sync --locked --dev
uv run pytest
```

O check `Backend tests` é obrigatório na `main`. Consulte `docs/decisions/ADR-0008-github-actions-ci.md`.

### Custo e governança

O projeto opera no **GitHub Free com orçamento de US$ 0,00**. O repositório é público e usa apenas runners padrão do GitHub, Dependabot e recursos gratuitos de proteção de branch. Runners maiores, ações pagas, apps pagos e planos pagos exigem ADR e aprovação explícita.

- Política reutilizável e agnóstica de linguagem: seção 11 de `RECIPE.md`.
- Decisão registrada: `docs/decisions/ADR-0009-github-free-plan-zero-cost.md`.
- Templates de PR e issue: `.github/`.
- Atualizações de dependências: `.github/dependabot.yml`.
- Vulnerabilidades: `SECURITY.md` (relato privado, não em issue pública).

## Documentação

- `requirements.md`: requisitos funcionais e não funcionais.
- `ROADMAP.md`: fases do produto.
- `CONTEXT.md`: tarefas e handoff.
- `CODE_INDEX.md`: índice do código.
- `docs/architecture.md`: visão arquitetural.
- `docs/api-contract.md`: contrato inicial da API.
- `docs/security.md`: requisitos de segurança.
- `docs/features/`: especificações de funcionalidades (core server, CI, governança, cliente web MVP e Android pós-MVP).
- `docs/integrations/`: avaliação e contrato das integrações.
- `docs/decisions/`: decisões arquiteturais.
- `SECURITY.md`: política de relato de vulnerabilidades.
- `.github/`: templates de PR/issue e configuração do Dependabot.

## Princípio de segurança

O backend é a fonte de verdade para o estado das solicitações, mas não substitui o mecanismo de autorização do agente. Uma aprovação só é efetiva quando o adaptador consegue entregar a decisão ao agente e confirmar o resultado conforme o protocolo suportado. O cliente web do MVP é uma visão autenticada desse estado, não uma fonte de verdade.
