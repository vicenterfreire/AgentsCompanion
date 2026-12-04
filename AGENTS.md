# Agent Monitor — Instruções para agentes de desenvolvimento

Este arquivo é a entrada de instruções para ferramentas que reconhecem `AGENTS.md`.

## Regra principal

Antes de qualquer trabalho, leia integralmente `RECIPE.md`. Ele contém as regras obrigatórias de desenvolvimento, documentação, ADRs, tarefas, diagramas, testes, Git e handoff.

Em caso de conflito, não ignore silenciosamente nenhuma regra: interrompa a tarefa e peça esclarecimento ao usuário. As instruções específicas abaixo complementam o Recipe.

## Contexto do produto

Agent Monitor é uma aplicação local para monitorar sessões de agentes de IA e encaminhar solicitações de autorização para um aplicativo Flutter conectado pela rede Wi-Fi local.

O sistema não executa modelos de IA e não concede permissões por conta própria. Ele coordena, registra e encaminha decisões humanas. O mecanismo que efetivamente bloqueia e libera uma operação pertence à integração oficial de cada agente.

## Stack-alvo aprovada para o MVP

- Backend: Python + FastAPI.
- Mobile: Flutter.
- Persistência: SQLite.
- Comunicação: REST para consultas e decisões; WebSocket para eventos em tempo real.
- Ambiente inicial: Windows 11, rede Wi-Fi local.
- Escopo: monitoramento e aprovação; sem controle geral de processos.

Não introduza outras tecnologias de infraestrutura sem ADR e aprovação do usuário.

## Ordem inicial de trabalho

1. Ler `RECIPE.md`, `README.md`, `requirements.md`, `CONTEXT.md`, `CODE_INDEX.md` e os ADRs.
2. Inspecionar o repositório e o ambiente existentes antes de criar ou sobrescrever arquivos.
3. Registrar divergências, riscos e dúvidas em `CONTEXT.md`.
4. Executar somente a primeira tarefa pendente autorizada.
5. Atualizar documentação, testes, `CONTEXT.md` e `CODE_INDEX.md` junto com cada alteração.

## Restrições específicas

- Não implementar cinco integrações em paralelo.
- Não declarar uma integração compatível com aprovação remota sem prova de conceito e teste end-to-end.
- Não simular aprovação real em produção. Simuladores são permitidos apenas em testes.
- Não aprovar automaticamente em timeout, erro, desconexão ou estado desconhecido.
- Não expor o servidor diretamente à internet.
- Não bindar em `0.0.0.0` por padrão.
- Não armazenar credenciais dos agentes.
- Não executar `git push`.
- Não substituir corpos de funções por comentários como `# TODO: implement`.
- Não adicionar dependências sem justificar sua necessidade.
- Não começar uma feature sem documento em `docs/features/` e ADRs necessários.
- Não alterar decisões aceitas sem propor ADR de substituição e obter aprovação.

## Critério de conclusão

Uma tarefa só pode ser marcada como `done` quando seus critérios de aceitação tiverem evidências verificáveis, incluindo testes aplicáveis. Se houver bloqueio, marque `blocked` e registre o próximo passo concreto em `CONTEXT.md`.
