# CONTEXT — Task Registry & Agent Handoff

Este arquivo é a fonte de verdade para o estado do trabalho. Atualize-o em cada tarefa. Consulte `RECIPE.md`.

## Estado atual

- **Project status:** planning — ambiente inspecionado; nenhum código de feature implementado
- **Current phase:** Phase 0 — Bootstrap e validação
- **Current task:** nenhuma; TASK-001 concluída, aguardando aprovação para iniciar TASK-002
- **Last updated:** 2026-12-04
- **Important:** não iniciar implementação de feature enquanto os documentos/ADRs necessários não estiverem aceitos.

## Ambiente verificado (TASK-001)

| Item | Resultado |
|---|---|
| Sistema operacional | Windows 11 26H2, build 26300.9974, x64. O registro reporta `ProductName` como "Windows 10 Home Single Language"; versão/build e Flutter indicam Windows 11. |
| Shell / agente | OpenCode em PowerShell; repositório em `C:\Users\vyraf\Documents\GitHub\agents-watcher`. |
| Python padrão | 3.14.7 (`C:\Users\vyraf\AppData\Local\Python\pythoncore-3.14-64`), acessível pelo alias `python`/`py`. |
| pip | 26.2.1 via `python -m pip`; o comando `pip` isolado não está no PATH. |
| Python alternativo | 3.13.5 em `C:\Users\vyraf\AppData\Local\Programs\Python\Python313`; pip 25.1.1. |
| uv | 0.12.3 em `C:\Users\vyraf\.local\bin\uv.exe`. |
| SQLite embutido | 3.50.4 no Python 3.14; 3.49.1 no Python 3.13. |
| Flutter | 3.47.7 stable; Dart 3.13.5; DevTools 2.60.0. |
| Android SDK usado pelo Flutter | `C:\Users\vyraf\AppData\Local\Android\Sdk`: platforms android-35/android-36, build-tools 36.0.0, platform-tools (adb 37.0.1). Sem cmdline-tools, emulador ou system images nesse diretório. |
| Android SDK alternativo | `ANDROID_HOME=C:\Android` contém apenas `cmdline-tools/latest` (sdkmanager 22.0). |
| Java | `JAVA_HOME` aponta para JDK 17.0.2 em `C:\Users\vyraf\Documents\Softwares\jdk-17.0.2`; o `java` do PATH é 1.8.0_503. |
| Git | 2.51.1. O diretório **não é um repositório Git**; `user.name` e `user.email` globais já configurados. |
| Node/npm | Node 22.21.0; npm 11.18.0 (não exigidos pelo MVP). |
| Dispositivos Flutter | Windows desktop e Edge web; nenhum dispositivo/emulador Android conectado. |
| Rede local | Wi-Fi IPv4 `192.168.15.130/24`; perfil de rede do Windows marcado como **Public**. |
| CLIs de agentes | `claude`, `codex`, `gemini` e `cursor` não encontrados; `gh` não encontrado; existe shim `copilot` do VS Code. |
| Espaço em disco | ~11,6 GB livres em `C:` (risco para builds Android/emulador). |

## Divergências, riscos e lacunas (TASK-001)

1. **Git não inicializado.** O fluxo obrigatório do `RECIPE.md` (branch por tarefa, commits semânticos) não pode começar sem inicializar o repositório e definir a branch principal. Nenhum commit foi criado nesta tarefa.
2. **Python 3.14 é o interpretador padrão.** Há risco de incompatibilidade de dependências do ecossistema FastAPI/testes. O Python 3.13.5 também está instalado e é a opção mais conservadora; a escolha precisa ser registrada antes de criar o ambiente virtual.
3. **Toolchain Android incompleto no SDK usado pelo Flutter.** `flutter doctor` reporta cmdline-tools ausente, licenças desconhecidas, nenhum emulador/dispositivo e nenhum system image. O SDK alternativo em `C:\Android` tem cmdline-tools, mas não está sendo usado pelo Flutter. É necessário alinhar `ANDROID_HOME`/caminho do SDK, aceitar licenças e criar/disponibilizar um dispositivo.
4. **Android e iOS no mesmo MVP, mas build iOS exige macOS.** O `requirements.md` cita Android/iOS; neste ambiente Windows só é possível compilar/testar Android (ou web). É preciso decidir se a validação mobile do MVP será somente Android ou se haverá ambiente macOS.
5. **Firewall/rede.** O perfil Wi-Fi está como `Public`, o que tende a bloquear conexões de entrada. O requisito de firewall do `docs/security.md` precisa ser detalhado e validado antes do teste com celular.
6. **Contrato da API incompleto para o MVP.** Faltam endpoints/contratos de pareamento e revogação de dispositivo, histórico/auditoria de decisões, evento de mudança de estado de entrega (`delivery_*`) e mecanismo de reconciliação de pendências após reinício. Resolver antes da TASK-004.
7. **Estratégia de acesso ao SQLite não decidida.** O ADR-0002 exige avaliar ORM/migração antes de adotar. É necessário ADR ou decisão documentada antes da TASK-003.
8. **Ambiguidade de status em `docs/architecture.md`.** O texto "Baseline proposta/aprovada" não é inequívoco; os ADRs estão como `Accepted`. Recomenda-se fixar o status como aceito/atual em tarefa documental futura.
9. **Health check e autenticação.** O contrato diz que autenticação é obrigatória em todos os endpoints, exceto pareamento; `/health` não tem exceção explícita. Definir se health será autenticado ou isento.
10. **Integrações ainda são pesquisa.** Nenhuma CLI de agente está instalada e nenhum contrato foi validado; não há suporte a aprovação comprovado. Isso está alinhado com o planejado, mas a TASK-005 depende de instalar/fixar uma versão do Claude Code.
11. **Sem código, testes ou arquivos de dependência.** O repositório contém apenas 25 arquivos Markdown. A estrutura em `CODE_INDEX.md` é planejada, não implementada.
12. **Espaço em disco baixo para Android.** ~11,6 GB livres podem ser insuficientes para SDK, emulador e builds; monitorar antes da fase mobile.

## Decisões que precisam de aprovação antes da implementação

- Inicializar o repositório Git, definir branch principal e estratégia de branches.
- Escolher Python 3.13 ou 3.14 como base do backend.
- Escolher gerenciador de dependências/ambiente (`uv` x `venv` + pip).
- Definir a estratégia de persistência SQLite (sqlite3 direto x SQLAlchemy x outra) via ADR.
- Confirmar escopo mobile inicial: Android apenas ou Android + iOS com ambiente macOS.
- Resolver lacunas do contrato de API/pareamento antes da TASK-004.

## Tasks

### TASK-001: Inspecionar repositório e preparar bootstrap documental
- Feature: [Core Server](docs/features/core-server.md) (link contextual; esta tarefa não implementa a feature)
- Status: done
- Context: projeto Agent Monitor recém-especificado; `RECIPE.md` já existe e é obrigatório.
- Problem solved: evitar sobrescrever trabalho existente e garantir que OpenCode compreenda regras, estrutura e decisões.
- Architecture design: consultar [architecture.md](docs/architecture.md) e ADRs `docs/decisions/`.
- Acceptance criteria:
  - [x] Ler `RECIPE.md`, `AGENTS.md`, `README.md`, `requirements.md`, `ROADMAP.md`, `CONTEXT.md` e ADRs.
  - [x] Inspecionar arquivos e ferramentas já existentes.
  - [x] Registrar versões de Python, Flutter e sistema operacional.
  - [x] Identificar divergências entre documentação e ambiente.
  - [x] Não sobrescrever arquivos existentes sem comparar e preservar conteúdo útil.
  - [x] Atualizar `CODE_INDEX.md` e este arquivo.
- Next steps: concluída. Aguardar aprovação do usuário para iniciar a TASK-002 (domínio e testes do ciclo de aprovação) e para registrar as decisões pendentes listadas acima.
- Notes: executada em 2026-12-04. Evidências: 25 arquivos Markdown inspecionados e todos os links Markdown locais validados; versões coletadas via `python --version`, `py -0p`, `flutter --version`, `flutter doctor -v`, `flutter devices`, `git --version`, `uv --version`, `adb version` e `sdkmanager --version`; nenhum código-fonte ou repositório Git existente. Arquivos alterados: `CONTEXT.md`, `CODE_INDEX.md`. Nenhum `git push` executado; nenhum teste aplicável nesta tarefa.

### TASK-002: Implementar domínio e testes do ciclo de aprovação
- Feature: [Core Server](docs/features/core-server.md)
- Status: pending
- Context: iniciar somente após TASK-001 e confirmação dos ADRs relevantes.
- Problem solved: estabelecer regras de negócio confiáveis e independentes de FastAPI/SQLite.
- Architecture design: domínio e casos de uso descritos em `docs/architecture.md`; sequência em `docs/features/core-server.md`.
- Acceptance criteria:
  - [ ] Entidades e estados implementados.
  - [ ] Decisão única e idempotente.
  - [ ] Expiração fail-closed.
  - [ ] Testes de concorrência e transições.
- Next steps: decompor em tarefas menores antes de implementar.
- Notes: não criar abstrações genéricas sem necessidade concreta.

### TASK-003: Implementar persistência SQLite
- Feature: [Core Server](docs/features/core-server.md)
- Status: pending
- Context: domínio e contratos definidos.
- Problem solved: preservar sessões, eventos e decisões.
- Architecture design: consultar ADR de persistência.
- Acceptance criteria:
  - [ ] Migrações/estrutura reproduzíveis.
  - [ ] Foreign keys e transações habilitadas.
  - [ ] Testes de repositório.
  - [ ] Recuperação segura após reinício.
- Next steps: detalhar tarefas após TASK-002.
- Notes: nenhuma dependência de banco externo.

### TASK-004: Implementar API REST e WebSocket
- Feature: [Core Server](docs/features/core-server.md)
- Status: pending
- Context: casos de uso e persistência disponíveis.
- Problem solved: expor dados e eventos ao cliente mobile.
- Architecture design: consultar `docs/api-contract.md` e ADR de comunicação.
- Acceptance criteria:
  - [ ] Endpoints documentados e testados.
  - [ ] WebSocket autenticado.
  - [ ] Sincronização após reconexão.
  - [ ] Persistir antes de publicar evento.
- Next steps: decompor após TASK-003.
- Notes: decisões críticas de aprovação via REST.

### TASK-005: Integrar Claude Code
- Feature: [Agent Integrations](docs/features/agent-integrations.md)
- Status: pending
- Context: core server testado.
- Problem solved: interceptar solicitação real e devolver decisão humana ao agente.
- Architecture design: adapter isolado; contrato documentado em `docs/integrations/claude-code.md`.
- Acceptance criteria:
  - [ ] Versão e contrato oficial registrados.
  - [ ] Hook bloqueia até decisão ou timeout.
  - [ ] Aprovação permite operação original.
  - [ ] Rejeição impede operação original.
  - [ ] Falhas são fail-closed.
  - [ ] Teste end-to-end reproduzível.
- Next steps: validar documentação oficial e construir prova de conceito.
- Notes: não alegar suporte antes dos testes.

### TASK-006: Implementar aplicativo Flutter
- Feature: [Mobile Client](docs/features/mobile-client.md)
- Status: pending
- Context: API e WebSocket estáveis.
- Problem solved: permitir monitoramento e decisões pelo celular.
- Architecture design: cliente REST + WebSocket; detalhes em feature doc.
- Acceptance criteria:
  - [ ] Pareamento seguro.
  - [ ] Dashboard e sessões.
  - [ ] Aprovações com estados claros.
  - [ ] Reconexão e sincronização.
  - [ ] Dados desatualizados identificados.
- Next steps: decompor em tarefas menores após API.
- Notes: push externo fora do MVP.

### TASK-007: Investigar e integrar Codex
- Feature: [Agent Integrations](docs/features/agent-integrations.md)
- Status: pending
- Context: core e primeira integração validados.
- Problem solved: adicionar suporte ao Codex.
- Architecture design: adapter específico baseado em protocolo oficial.
- Acceptance criteria:
  - [ ] Produto/versão/protocolo registrados.
  - [ ] Fluxo real de aprovação validado.
  - [ ] Testes de contrato e end-to-end.
- Next steps: produzir prova de conceito.
- Notes: não assumir equivalência entre protocolo e hooks.

### TASK-008: Investigar Gemini CLI, Cursor e GitHub Copilot
- Feature: [Agent Integrations](docs/features/agent-integrations.md)
- Status: pending
- Context: primeira integração real concluída.
- Problem solved: avaliar suporte das ferramentas restantes.
- Architecture design: um adapter por mecanismo comprovado.
- Acceptance criteria:
  - [ ] Cada produto e versão identificados.
  - [ ] Capacidades de monitoramento e aprovação separadas.
  - [ ] Resultado documentado como supported, monitoring-only ou unsupported.
- Next steps: pesquisar documentação oficial e construir provas de conceito individuais.
- Notes: não generalizar capacidade de CLI para IDE ou extensão.

## Handoff

Quando interromper uma tarefa:
1. Atualize o status.
2. Registre arquivos alterados.
3. Registre testes executados e resultados.
4. Registre bloqueios.
5. Escreva o próximo passo concreto.
6. Nunca deixe `in-progress` sem próximo passo.
