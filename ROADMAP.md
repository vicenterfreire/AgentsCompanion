# Roadmap — Agent Monitor

## Princípios

- Entregar fatias verticais funcionais.
- Validar o fluxo real de autorização antes de ampliar integrações.
- Não desenvolver todas as integrações simultaneamente.
- Cada fase exige critérios de aceite e atualização de `CONTEXT.md`.

## Fase 0 — Bootstrap e validação

- Inspecionar ambiente e ferramentas instaladas.
- Confirmar versões suportadas do Python, Flutter e agentes.
- Confirmar ADRs e documentação.
- Criar estrutura mínima do repositório.
- Definir comandos de desenvolvimento e testes.
- Configurar CI no GitHub Actions e status check obrigatório na `main`.
- Adicionar templates de PR/issue, Dependabot e política de custo zero no `RECIPE.md`.

## Fase 1 — Backend Core

- Domínio de agentes, sessões, eventos e aprovações.
- Persistência SQLite.
- Serviços de aplicação.
- API REST.
- WebSocket.
- Autenticação e pareamento local.
- Testes unitários e de integração.
- Adaptador simulado para validar o ciclo de aprovação.

## Fase 2 — Claude Code end-to-end

- Pesquisar e fixar a versão/contrato do hook suportado.
- Implementar integração por hook.
- Validar bloqueio, espera, allow e deny.
- Validar timeout, cancelamento e indisponibilidade.
- Registrar evidências e limitações.

## Fase 3 — Cliente Web (MVP)

- Decidir autenticação/token no navegador.
- Configuração do endereço do servidor.
- Pareamento e autenticação.
- Dashboard.
- Lista e detalhes de sessões.
- Caixa de entrada de aprovações.
- Decisão e confirmação.
- Reconexão e sincronização via REST.
- Histórico.
- Build Flutter Web e testes locais com Edge.

## Fase 4 — Integrações adicionais

Ordem inicial sugerida: Codex, Gemini CLI, GitHub Copilot e Cursor. A ordem pode mudar após a pesquisa de viabilidade. Cada integração exige feature doc, ADR quando houver decisão arquitetural e teste ponta a ponta.

## Fase 5 — Estabilização

- Testes de carga leve e concorrência.
- Recuperação de falhas.
- Revisão de segurança.
- Logs e diagnóstico.
- Inicialização em background no Windows, se aprovada em ADR.
- Documentação de instalação e uso.

## Fase 6 — Aplicativo Android (pós-MVP)

- Completar toolchain Android, licenças, emulador/dispositivo.
- Reutilizar o cliente Flutter do MVP web.
- Ajustar armazenamento seguro de token e ciclo de vida mobile.
- Validar o fluxo de aprovação no Android.

## Fora do roadmap do MVP

Acesso remoto, VPN integrada, push notifications externas, multiusuário, multi-host, automações de aprovação e gerenciamento de processos.
