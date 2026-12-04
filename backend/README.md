# Agent Monitor Backend

Backend local em Python 3.13, gerenciado com `uv`.

## Requisitos

- Python 3.13
- `uv`

## Preparar ambiente

```powershell
cd backend
uv sync --dev
```

## Executar testes

```powershell
uv run pytest
```

## Estrutura atual

- `src/agent_monitor/domain/`: domínio independente de FastAPI, SQLite e SDKs de agentes.
- `tests/`: testes automatizados do domínio.

A API REST/WebSocket, a persistência e os adaptadores serão adicionados nas tarefas seguintes.
