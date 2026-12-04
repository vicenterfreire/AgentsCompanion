# Requirements — Agent Monitor MVP

- **Status:** Baseline aprovada para planejamento; detalhes de integração sujeitos a validação.
- **Produto:** Agent Monitor
- **Versão:** 0.1
- **Plataforma inicial:** Windows 11 + cliente web na mesma rede Wi-Fi; aplicativo Android previsto para depois do MVP (ADR-0007)

## 1. Visão do produto

O Agent Monitor é um gateway local de monitoramento e aprovação. Ele recebe eventos de adaptadores associados a agentes de IA, mantém o estado conhecido das sessões e encaminha solicitações de autorização para um cliente web Flutter (MVP) e, posteriormente, para um aplicativo Android que reutiliza o mesmo código Flutter quando viável.

O sistema não executa agentes, não interpreta comandos com LLM e não concede autorização automaticamente.

## 2. Usuários e cenário principal

Um desenvolvedor executa um ou mais agentes no PC. Quando um agente solicita uma operação que exige permissão, o adaptador envia a solicitação ao Agent Monitor. O cliente web recebe a atualização e permite que o usuário aprove ou rejeite. O adaptador entrega a decisão ao mecanismo original do agente.

## 3. Escopo

### Dentro do MVP

- Backend local em Python/FastAPI.
- Persistência SQLite.
- API REST e WebSocket.
- Pareamento e autenticação do cliente web.
- Registro de agentes e sessões.
- Registro de eventos e último estado conhecido.
- Solicitações de aprovação pendentes.
- Aprovar e rejeitar solicitações.
- Timeout com comportamento fail-closed.
- Recuperação de pendências após reconexão/reinício, respeitando expiração.
- Histórico de eventos e decisões.
- Primeira integração real com Claude Code.
- Adaptador simulado para testes automatizados.

### Fora do MVP

- Acesso pela internet ou VPN.
- Push notification via FCM/APNs.
- Aplicativo Android/iOS nativo dentro do MVP (o Android é pós-MVP; iOS não está no roadmap inicial).
- Gerenciamento de processos, pausa/retomada ou encerramento de agentes.
- Execução remota de comandos.
- Chat com agentes.
- Regras automáticas de aprovação.
- Multiusuário e múltiplos computadores.
- Sincronização em nuvem.
- Garantia de compatibilidade de aprovação para todas as ferramentas listadas.

## 4. Agentes-alvo

| Agente | Objetivo inicial | Condição para declarar suporte |
|---|---|---|
| Claude Code | Primeira integração real | Hook de autorização testado ponta a ponta |
| Codex | Integração posterior | Protocolo oficial e fluxo de decisão validados |
| Gemini CLI | Integração posterior | Hook/API capaz de bloquear e devolver decisão validado |
| Cursor | Investigação | Mecanismo suportado para interceptar e responder autorização |
| GitHub Copilot | Investigação | Produto/superfície exata e mecanismo de autorização validados |

Não generalizar capacidades entre CLI, IDE, extensões e aplicativos de uma mesma marca. Registrar produto, versão, sistema operacional, recurso utilizado e limitações no documento da integração.

## 5. Requisitos funcionais

| ID | Requisito | Prioridade |
|---|---|---|
| FR-001 | Registrar adaptadores/agentes conhecidos | Must |
| FR-002 | Registrar sessões de agentes | Must |
| FR-003 | Atualizar estado conhecido da sessão | Must |
| FR-004 | Registrar eventos de atividade | Must |
| FR-005 | Receber solicitação de aprovação | Must |
| FR-006 | Persistir solicitação antes de notificar clientes | Must |
| FR-007 | Notificar cliente web via WebSocket | Must |
| FR-008 | Consultar solicitações pendentes via REST | Must |
| FR-009 | Exibir detalhes suficientes para decisão | Must |
| FR-010 | Aprovar uma solicitação pendente | Must |
| FR-011 | Rejeitar uma solicitação pendente | Must |
| FR-012 | Encaminhar decisão ao adaptador solicitante | Must |
| FR-013 | Expirar solicitações após prazo configurado | Must |
| FR-014 | Impedir decisões duplicadas ou conflitantes | Must |
| FR-015 | Recuperar dados persistidos após reinício | Must |
| FR-016 | Autenticar cliente web pareado | Must |
| FR-017 | Reconectar WebSocket e sincronizar estado | Must |
| FR-018 | Exibir estado de conexão e frescor dos dados | Must |
| FR-019 | Consultar histórico de eventos e decisões | Must |
| FR-020 | Expor capacidades e limitações de cada integração | Must |
| FR-021 | Filtrar histórico por agente/sessão | Should |
| FR-022 | Exibir erros e conclusão de sessões | Should |

## 6. Requisitos não funcionais

| ID | Requisito |
|---|---|
| NFR-001 | Operação local, sem dependência obrigatória de cloud |
| NFR-002 | Compatibilidade inicial com Windows 11 |
| NFR-003 | Baixo consumo de CPU e memória em idle |
| NFR-004 | Persistência transacional das decisões |
| NFR-005 | Datas armazenadas em UTC |
| NFR-006 | Tipagem estática sempre que viável no backend |
| NFR-007 | Testes automatizados para regras críticas |
| NFR-008 | Autenticação obrigatória em REST e WebSocket |
| NFR-009 | Não expor o servidor à internet por padrão |
| NFR-010 | Nenhuma aprovação automática em erro, timeout ou estado ambíguo |
| NFR-011 | Logs sem tokens, segredos ou conteúdo sensível desnecessário |
| NFR-012 | Interface web informa quando os dados estão desatualizados |

## 7. Regras de negócio de aprovação

1. Toda solicitação possui UUID interno e identificador externo quando fornecido pelo agente.
2. A solicitação deve ser persistida antes de ser publicada no WebSocket.
3. Apenas solicitações `pending` podem receber decisão.
4. A primeira decisão válida é definitiva.
5. Repetir a mesma decisão deve retornar o resultado já registrado sem reaplicar efeitos.
6. Uma decisão conflitante posterior deve retornar conflito.
7. Timeout resulta em `expired` e nunca em aprovação.
8. Falha de comunicação ou indisponibilidade não pode resultar em aprovação.
9. O adaptador é responsável por entregar a decisão ao protocolo original e tratar falhas.
10. O sistema deve distinguir decisão registrada de decisão efetivamente entregue ao agente.
11. Solicitações pendentes encontradas após reinício devem ser reconciliadas com o adaptador; se não for possível provar que continuam válidas, devem ser canceladas/expiradas de forma segura, nunca aprovadas.
12. Não armazenar argumentos secretos desnecessários; aplicar política de redação antes de persistir ou exibir payloads.

## 8. Estados

### Sessão

`starting`, `running`, `waiting_approval`, `completed`, `failed`, `unknown`.

`unknown` significa que o sistema não tem evidência atual suficiente para afirmar o estado funcional. Não equivale a `failed` ou `completed`.

### Solicitação

`pending`, `approved`, `rejected`, `expired`, `cancelled`.

O estado de entrega da decisão deve ser modelado separadamente, por exemplo: `not_applicable`, `pending_delivery`, `delivered`, `delivery_failed`. Não confundir estado da decisão com estado da entrega.

## 9. Critérios de aceite do MVP

- [ ] Backend inicia localmente e persiste dados em SQLite.
- [ ] Cliente web pode ser pareado com autenticação.
- [ ] Sessões e eventos são apresentados no cliente web.
- [ ] Uma solicitação real do Claude Code chega ao cliente web.
- [ ] Aprovação permite a operação original por meio do hook oficial.
- [ ] Rejeição impede a operação original.
- [ ] Timeout não aprova a operação.
- [ ] Desconexão do cliente web não perde a solicitação persistida.
- [ ] Decisões duplicadas não produzem efeitos duplicados.
- [ ] Reinício do servidor não transforma pendência em aprovação.
- [ ] Histórico permanece disponível após reinício.
- [ ] Testes automatizados cobrem concorrência, timeout, reconexão e falhas.

## 10. Restrições de implementação

- Monólito modular; sem microsserviços.
- Sem broker externo no MVP.
- Sem Redis.
- Sem PostgreSQL.
- Sem LLM no backend.
- Sem dependência de cloud.
- Não introduzir abstrações genéricas antes de existir ao menos um segundo caso real que as justifique.
- Toda decisão arquitetural adicional exige ADR e aprovação do usuário, conforme `RECIPE.md`.
