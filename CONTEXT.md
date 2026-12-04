# CONTEXT — Task Registry & Agent Handoff

Este arquivo é a fonte de verdade para o estado do trabalho. Atualize-o em cada tarefa. Consulte `RECIPE.md`.

## Estado atual

- **Project status:** domínio implementado; CI e governança ativas com custo zero; API, persistência, adaptadores e cliente pendentes
- **Current phase:** Phase 0 — Infraestrutura e governança (escopo atual concluído); Phase 1 aguarda a TASK-003
- **Current task:** nenhuma; TASK-011 concluída, aguardando revisão do usuário antes de retomar a TASK-003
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
| Git | 2.51.1. Repositório inicializado em 2026-12-04; branch principal `main`; remoto `origin` = `vicenterfreire/AgentsCompanion`; `user.name` e `user.email` globais configurados. |
| Node/npm | Node 22.21.0; npm 11.18.0 (não exigidos pelo MVP). |
| Dispositivos Flutter | Windows desktop e Edge web; nenhum dispositivo/emulador Android conectado. |
| Rede local | Wi-Fi IPv4 `192.168.15.130/24`; perfil de rede do Windows marcado como **Public**. |
| CLIs de agentes | `claude`, `codex`, `gemini` e `cursor` não encontrados; existe shim `copilot` do VS Code. `gh` 2.106.1 instalado em `C:\Program Files\GitHub CLI` (fora do `PATH`), autenticado via `GH_TOKEN`. |
| Espaço em disco | ~11,6 GB livres em `C:` (risco para builds Android/emulador). |

## Divergências, riscos e lacunas (TASK-001)

1. **Git inicializado.** Resolvido em 2026-12-04: repositório inicializado, baseline `0184812`, `main` com PR obrigatório e bypass de admin. Status check obrigatório entra na TASK-010.
2. **Python 3.14 é o interpretador padrão.** Há risco de incompatibilidade de dependências do ecossistema FastAPI/testes. O Python 3.13.5 também está instalado e é a opção mais conservadora; a escolha precisa ser registrada antes de criar o ambiente virtual.
3. **Toolchain Android incompleto no SDK usado pelo Flutter.** `flutter doctor` reporta cmdline-tools ausente, licenças desconhecidas, nenhum emulador/dispositivo e nenhum system image. O SDK alternativo em `C:\Android` tem cmdline-tools, mas não está sendo usado pelo Flutter. Deixou de bloquear o MVP após ADR-0007; é pré-requisito da TASK-009.
4. **Android e iOS no mesmo MVP, mas build iOS exige macOS.** Resolvido por ADR-0007: o MVP usa Flutter Web; Android fica para a Fase 6 (pós-MVP) e iOS não está no roadmap inicial.
5. **Firewall/rede.** O perfil Wi-Fi está como `Public`, o que tende a bloquear conexões de entrada. O requisito de firewall do `docs/security.md` precisa ser detalhado e validado antes do teste com o cliente web em outro dispositivo da rede.
6. **Contrato da API incompleto para o MVP.** Faltam endpoints/contratos de pareamento e revogação de dispositivo, histórico/auditoria de decisões, evento de mudança de estado de entrega (`delivery_*`) e mecanismo de reconciliação de pendências após reinício. Resolver antes da TASK-004.
7. **Estratégia de acesso ao SQLite não decidida.** O ADR-0002 exige avaliar ORM/migração antes de adotar. É necessário ADR ou decisão documentada antes da TASK-003.
8. **Status da arquitetura.** Resolvido: `docs/architecture.md` agora declara status "Aceita para o MVP" e remete decisões novas a ADR.
9. **Health check e autenticação.** O contrato diz que autenticação é obrigatória em todos os endpoints, exceto pareamento; `/health` não tem exceção explícita. Definir se health será autenticado ou isento.
10. **Integrações ainda são pesquisa.** Nenhuma CLI de agente está instalada e nenhum contrato foi validado; não há suporte a aprovação comprovado. Isso está alinhado com o planejado, mas a TASK-005 depende de instalar/fixar uma versão do Claude Code.
11. **Sem código, testes ou arquivos de dependência.** No momento da inspeção (TASK-001), o repositório continha apenas 25 arquivos Markdown. A estrutura em `CODE_INDEX.md` é planejada, não implementada.
12. **Espaço em disco baixo para Android.** ~11,6 GB livres podem ser insuficientes para SDK, emulador e builds; monitorar antes da Fase 6 (Android).
13. **Checks de terceiros.** O PR mostra um check do GitGuardian que não foi configurado por este projeto e não é obrigatório. Antes de depender de qualquer app de terceiros, confirmar o free tier e registrar a decisão (ADR-0009).

## Decisões aprovadas (2026-12-04)

- Git inicializado; baseline em `chore/bootstrap-baseline` e ponteiro `main` criado sem commit direto na branch principal.
- Backend em Python 3.13.5.
- Ambiente e dependências gerenciados com `uv`.
- Cliente web Flutter como MVP, antes do aplicativo Android (ADR-0007).
- Decomposição da TASK-002 aprovada.
- CI no GitHub Actions com status check obrigatório `Backend tests` (ADR-0008).
- Proteção mínima da `main`: PR obrigatório, sem force-push/exclusão, conversas resolvidas; admin pode contornar.
- Plano GitHub Free com orçamento de custo zero como restrição permanente e política agnóstica de linguagem no `RECIPE.md` (ADR-0009).

## Decisões que ainda precisam de aprovação

- Definir a estratégia de persistência SQLite (sqlite3 direto x SQLAlchemy x outra) via ADR.
- Decidir autenticação e armazenamento de token no navegador antes da TASK-006 (ADR-0007).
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
- Status: done
- Context: TASK-001 concluída; ADR-0001, ADR-0004 e ADR-0005 aceitos; Python 3.13.5 e `uv` aprovados.
- Problem solved: estabelecer regras de negócio confiáveis e independentes de FastAPI/SQLite.
- Architecture design: domínio e casos de uso descritos em `docs/architecture.md`; sequência em `docs/features/core-server.md`.
- Acceptance criteria:
  - [x] Entidades e estados implementados.
  - [x] Decisão única e idempotente.
  - [x] Expiração fail-closed.
  - [x] Testes de concorrência e transições.
- Minor tasks:
  - [x] TASK-002.1: Bootstrap do backend com Python 3.13.5, `uv`, `pyproject.toml` e pytest.
  - [x] TASK-002.2: Entidades, enums e invariantes de agentes, sessões e eventos.
  - [x] TASK-002.3: Ciclo de aprovação com decisão única, idempotência, cancelamento e expiração fail-closed.
  - [x] TASK-002.4: Estado de entrega separado da decisão.
  - [x] TASK-002.5: Testes de transições, concorrência, UTC e documentação.
- Next steps: concluída. Aguardar aprovação para iniciar TASK-003, precedida de ADR sobre a estratégia de acesso ao SQLite.
- Notes: evidência: `uv run pytest` em `backend/` → **29 passed**. Arquivos: `backend/pyproject.toml`, `backend/README.md`, `backend/src/agent_monitor/domain/**`, `backend/tests/**`, `CODE_INDEX.md`, `CONTEXT.md`. O lock em memória do agregado protege a instância única; a atomicidade transacional final será responsabilidade da persistência (TASK-003).

### TASK-003: Implementar persistência SQLite
- Feature: [Core Server](docs/features/core-server.md)
- Status: pending
- Context: domínio e contratos definidos; TASK-002 concluída.
- Problem solved: preservar sessões, eventos e decisões.
- Architecture design: consultar ADR-0002; a estratégia de acesso (sqlite3 direto x SQLAlchemy x outra) ainda exige decisão documentada.
- Acceptance criteria:
  - [ ] Migrações/estrutura reproduzíveis.
  - [ ] Foreign keys e transações habilitadas.
  - [ ] Testes de repositório.
  - [ ] Recuperação segura após reinício.
- Next steps: propor ADR de acesso ao SQLite e obter aprovação; depois decompor em tarefas menores.
- Notes: nenhuma dependência de banco externo; a decisão de ORM/migração não pode ser implícita (ADR-0002).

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

### TASK-006: Implementar cliente web Flutter (MVP)
- Feature: [Web Client](docs/features/web-client.md)
- Status: pending
- Context: API e WebSocket estáveis; ADR-0007 aceito.
- Problem solved: permitir monitoramento e decisões pelo navegador antes de implementar o aplicativo Android.
- Architecture design: Flutter Web; cliente REST + WebSocket; detalhes em feature doc.
- Acceptance criteria:
  - [ ] Pareamento seguro adaptado ao navegador.
  - [ ] Dashboard e sessões.
  - [ ] Aprovações com estados claros.
  - [ ] Reconexão e sincronização.
  - [ ] Dados desatualizados identificados.
  - [ ] Build Flutter Web executa localmente no Edge.
- Next steps: decompor em tarefas menores após API e decisão de autenticação/token no navegador.
- Notes: push externo fora do MVP; Android é pós-MVP (TASK-009).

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

### TASK-009: Implementar aplicativo Android (pós-MVP)
- Feature: [Mobile Client](docs/features/mobile-client.md)
- Status: pending
- Context: cliente web MVP validado; toolchain Android completo; ADR-0007 aceito.
- Problem solved: oferecer o mesmo monitoramento e aprovação em um aplicativo Android.
- Architecture design: reutilizar o cliente Flutter do MVP, adicionando o alvo Android e armazenamento seguro de token.
- Acceptance criteria:
  - [ ] Toolchain Android validado (cmdline-tools, licenças, emulador ou dispositivo).
  - [ ] Pareamento e token em armazenamento seguro da plataforma.
  - [ ] Dashboard, sessões e aprovações.
  - [ ] Reconexão e sincronização.
- Next steps: iniciar somente após estabilização do MVP web.
- Notes: não iniciar antes da Fase 6; push externo fora do MVP.

### TASK-010: Configurar CI e status check obrigatório
- Feature: [Continuous Integration](docs/features/continuous-integration.md)
- Status: done
- Context: repositório público no GitHub; `main` com PR obrigatório; backend testado com `uv` e `pytest`; ADR-0008 aceito; `gh` autenticado com permissão de admin.
- Problem solved: impedir merge de mudanças que quebrem os testes, com evidência objetiva e reproduzível.
- Architecture design: GitHub Actions em `.github/workflows/backend-ci.yml`; job `Backend tests`; detalhes em ADR-0008 e no feature doc.
- Acceptance criteria:
  - [x] Workflow executa em pull request e push para `main`.
  - [x] Dependências vêm de `uv.lock` e lock desatualizado falha.
  - [x] `uv run pytest` passa no CI.
  - [x] Check `Backend tests` é obrigatório na `main`.
  - [x] Documentação atualizada.
- Next steps: concluída. Aguardar revisão do usuário; a próxima implementação continua sendo a TASK-003, precedida de ADR do SQLite.
- Notes: evidências — PR #1 mergeado em `b4fd198`; run `47426248659` (PR) e `47426372827` (push em `main`) com sucesso; probe PR #2 (run `47426505252`) falhou e ficou `mergeStateStatus=BLOCKED`, fechado sem merge. Proteção da `main`: PR obrigatório, check `Backend tests` obrigatório com `strict=true`, sem force-push/exclusão, conversas resolvidas; `enforce_admins=false` permite bypass de admin. Runner Linux; Windows continua validado localmente; renomear o job exige atualizar a regra de proteção.

### TASK-011: Governança do repositório e política de custo zero
- Feature: [Repository Governance](docs/features/repository-governance.md)
- Status: done
- Context: CI ativa; repositório público no GitHub Free; `gh` com permissão de admin; ADR-0009 aceito; usuário exige custo zero.
- Problem solved: padronizar contribuições, automatizar dependências e impedir custos involuntários de infraestrutura.
- Architecture design: templates em `.github/`, Dependabot semanal e política agnóstica de linguagem na seção 11 do `RECIPE.md`; detalhes no feature doc e na ADR-0009.
- Acceptance criteria:
  - [x] PR template e issue forms criados.
  - [x] Dependabot para GitHub Actions e `uv` configurado.
  - [x] Alertas e atualizações de segurança do Dependabot habilitados, ou limitação documentada.
  - [x] Política de custo zero documentada de forma agnóstica no `RECIPE.md`.
  - [x] ADR-0009 e feature doc aceitos.
  - [x] YAML validado e CI verde.
- Next steps: concluída. Aguardar revisão do usuário; a próxima implementação continua sendo a TASK-003, precedida de ADR do SQLite.
- Notes: evidências — PR #4 mergeado em `39cad77` com run `47427917214` (`Backend tests` verde); YAML de 5 arquivos validado; 29 testes locais; links Markdown locais resolvem; alertas de vulnerabilidade (HTTP 204) e correções automáticas (`enabled=true`) habilitados; labels `dependencies`, `github-actions`, `python` e `infrastructure` criados. Nenhum runner pago, ação paga, app pago ou plano pago foi adicionado. O check GitGuardian não é obrigatório e não deve ser tratado como dependência do projeto.

## Handoff

Quando interromper uma tarefa:
1. Atualize o status.
2. Registre arquivos alterados.
3. Registre testes executados e resultados.
4. Registre bloqueios.
5. Escreva o próximo passo concreto.
6. Nunca deixe `in-progress` sem próximo passo.
