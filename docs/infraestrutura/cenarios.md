# Cenários de teste do laboratório

Dezoito roteiros **planejados e não executados**. Usar dados sintéticos e registrar versão, ambiente e política. Toda alteração exige autorização válida; segredos e dados pessoais não devem aparecer nas evidências.

| Cenário | Objetivo | Estado |
|---|---|---|
| [LAB001](#lab001) | Criar usuário no Active Directory | Planejado |
| [LAB002](#lab002) | Adicionar usuário a grupo | Planejado |
| [LAB003](#lab003) | Solicitar aprovação de acesso restrito | Planejado |
| [LAB004](#lab004) | Receber e-mail coletado pelo GLPI | Planejado |
| [LAB005](#lab005) | Responder chamado com IA | Planejado |
| [LAB006](#lab006) | Detectar indisponibilidade pelo Zabbix | Planejado |
| [LAB007](#lab007) | Gerar incidente automaticamente | Planejado |
| [LAB008](#lab008) | Encaminhar ao agente especializado | Planejado |
| [LAB009](#lab009) | Executar diagnóstico de rede | Planejado |
| [LAB010](#lab010) | Registrar logs e evidências | Planejado |
| [LAB011](#lab011) | Validar webhook e consulta periódica | Planejado |
| [LAB012](#lab012) | Recuperar indisponibilidade e sincronização | Planejado |
| [LAB013](#lab013) | Validar identidade, conteúdo e auditoria | Planejado |
| [LAB014](#lab014) | Validar catálogo de autonomia e leitura sensível | Planejado |
| [LAB015](#lab015) | Validar plano aprovado e falha parcial | Planejado |
| [LAB016](#lab016) | Controlar conversa e orçamento de interações | Planejado |
| [LAB017](#lab017) | Validar monitoramento com dados incertos e manutenção | Planejado |
| [LAB018](#lab018) | Validar perfil de rede, simulação e backup | Planejado |

## LAB001 — Criar usuário no Active Directory {#lab001}

| Campo | Roteiro |
|---|---|
| Requisitos | RF016, RF017, RF028 |
| Pré-condições | OU isolada, usuário inexistente, executor delegado e aprovação válida quando exigida. |
| Passos | Abrir chamado no GLPI; o conector entrega contexto e identidade ao backend; validar política; aprovar se necessário; executar criação; consultar AD por canal independente. |
| Resultado esperado | Uma conta com identificador e atributos esperados; repetir solicitação não cria outra conta. |
| Evidência necessária | Pedido, decisão de política, execução e consulta sanitizada ao AD. |
| Estado | Planejado, não executado |

## LAB002 — Adicionar usuário a grupo {#lab002}

| Campo | Roteiro |
|---|---|
| Requisitos | RF022, RF024, RF025 |
| Pré-condições | Conta e grupo sintéticos existentes; grupo e operação dentro do escopo permitido. |
| Passos | Solicitar associação; avaliar restrição; aprovar se exigido; executar; consultar membros do grupo. |
| Resultado esperado | Associação somente ao grupo permitido, sem alterar outras associações. |
| Evidência necessária | Estado antes/depois, autorização e consulta independente da associação. |
| Estado | Planejado, não executado |

## LAB003 — Solicitar aprovação de acesso restrito {#lab003}

| Campo | Roteiro |
|---|---|
| Requisitos | RF057, RF058, RF059, RF075, RF102 |
| Pré-condições | Política exige aprovação e existe aprovador elegível separado do solicitante quando exigido. |
| Passos | Solicitar acesso A; manter pendente; processar chamado B; rejeitar um pedido; aprovar outro; revogar permissão antes de nova retomada. |
| Resultado esperado | A não produz efeito antes da decisão; B avança; rejeição e revogação bloqueiam execução; somente aprovação ainda válida permite agir. |
| Evidência necessária | Checkpoint, decisão autenticada, linha do tempo de B e ausência/presença do efeito conforme decisão. |
| Estado | Planejado, não executado |

## LAB004 — Receber e-mail coletado pelo GLPI {#lab004}

| Campo | Roteiro |
|---|---|
| Requisitos | RF001, RF010, RF015 |
| Pré-condições | GLPI, API e coletor de e-mail de laboratório disponíveis; caixas sintéticas locais, solicitante conhecido e integração autenticada. |
| Passos | Enviar e-mail sintético ao suporte local; GLPI coleta e cria ticket; receber evento ou consultar API; repetir a entrega e consultar o vínculo de execução. |
| Resultado esperado | Um chamado oficial no GLPI e uma referência local de automação; nenhuma abertura de atendimento próprio na plataforma. |
| Evidência necessária | Referência da mensagem, registro de coleta, ID do ticket GLPI, ID da execução e evento de deduplicação. |
| Estado | Planejado, não executado |

## LAB005 — Responder chamado com IA {#lab005}

| Campo | Roteiro |
|---|---|
| Requisitos | RF006, RF007, RF008 |
| Pré-condições | Chamado de dúvida conhecido; contexto permitido e modelo configurado. |
| Passos | Encaminhar ao agente; gerar resposta fundamentada; publicar via conector no GLPI; consultar a resposta externa; solicitar somente transição autorizada conforme política de confirmação do ITSM. |
| Resultado esperado | Resposta identificada como IA e vinculada ao chamado; falta de base encaminha ao técnico. |
| Evidência necessária | Entrada sintética, resposta, versão do modelo/prompt, histórico e decisão de encerramento. |
| Estado | Planejado, não executado |

## LAB006 — Detectar indisponibilidade pelo Zabbix {#lab006}

| Campo | Roteiro |
|---|---|
| Requisitos | RF041, RF044 |
| Pré-condições | VM sintética monitorada; regra de coleta e limiar definidos. |
| Passos | Registrar estado saudável; interromper a VM ou serviço de teste; aguardar condição da regra; consultar evento; restaurar serviço. |
| Resultado esperado | Evento identifica o alvo e horário; recuperação é observada por nova coleta, sem tratar lacuna como sucesso. |
| Evidência necessária | Amostras, regra, evento de falha e coleta após recuperação. |
| Estado | Planejado, não executado |

## LAB007 — Gerar incidente automaticamente {#lab007}

| Campo | Roteiro |
|---|---|
| Requisitos | RF045, RF047, RF050 |
| Pré-condições | Evento Zabbix conhecido e regra de criação no ITSM externo habilitada. |
| Passos | Enviar evento; solicitar criação no GLPI via conector ou integração autorizada; reenviar o evento; consultar correlação externa; enviar recuperação conforme política. |
| Resultado esperado | Um incidente oficial no GLPI ligado ao evento, sem duplicação na reentrega e com histórico de atualização. |
| Evidência necessária | Identificadores do evento e do chamado, consulta de unicidade e linha do tempo. |
| Estado | Planejado, não executado |

## LAB008 — Encaminhar ao agente especializado {#lab008}

| Campo | Roteiro |
|---|---|
| Requisitos | RF004, RF005, RF052, RF053, RF065 |
| Pré-condições | Agentes com capacidades e estado de habilitação conhecidos; conjunto de chamados rotulado. |
| Passos | Enviar pedido de identidades; registrar intenção e escolha; repetir com agente desabilitado e entrada ambígua. |
| Resultado esperado | Escolha compatível e rastreável; agente desabilitado não recebe tarefa; ambiguidade segue à triagem. |
| Evidência necessária | Rótulo esperado, entrada, decisão resumida, configuração e registro de encaminhamento. |
| Estado | Planejado, não executado |

## LAB009 — Executar diagnóstico de rede {#lab009}

| Campo | Roteiro |
|---|---|
| Requisitos | RF031, RF032, RF037, RF038 |
| Pré-condições | Equipamento isolado, conector e lista permitida de comandos definidos. |
| Passos | Solicitar diagnóstico de conectividade; avaliar política; executar consulta; repetir com comando proibido e destino inacessível. |
| Resultado esperado | Observação com origem e horário; comando proibido não executa; falha de comunicação é explícita. |
| Evidência necessária | Comando sanitizado, decisão, alvo, saída permitida e consulta de estado. |
| Estado | Planejado, não executado |

## LAB010 — Registrar logs e evidências {#lab010}

| Campo | Roteiro |
|---|---|
| Requisitos | RF063, RF084, RF103, RF104, RF105 |
| Pré-condições | Execução sintética com chamado, ferramenta, decisão e resultado; operador autorizado. |
| Passos | Executar fluxo; buscar por identificador; consultar histórico; tentar acesso sem privilégio; inspecionar presença de segredos. |
| Resultado esperado | Trilha reconstruível com ator e resultado; acesso indevido negado; nenhuma senha ou token bruto nos registros. |
| Evidência necessária | Eventos correlacionados, recusas e revisão sanitizada dos campos registrados. |
| Estado | Planejado, não executado |

Consultar os critérios completos nos [requisitos por módulo](../requisitos/funcionais.md) e registrar resultados conforme a [estratégia de testes](../desenvolvimento/estrategia-testes.md). Roteiros LAB complementam os casos CT-RF da matriz; não substituem a cobertura individual de cada requisito.

## LAB011 — Validar webhook e consulta periódica {#lab011}

| Campo | Roteiro |
|---|---|
| Requisitos | RF001, RF003, RF014 e RF015 |
| Pré-condições | Contrato ITSM com fixtures de dois fornecedores; GLPI com API e modo de ingestão disponíveis na versão configurada |
| Passos | Criar ticket no GLPI; executar polling paginado, reiniciar após persistir uma página e retomar; testar webhook autenticado e inválido; reentregar o mesmo evento e a mesma revisão por polling |
| Resultado esperado | Todos os eventos persistidos, cursor sem perda, evento inválido recusado, uma execução elegível por mudança e dados normalizados equivalentes para fixtures equivalentes |
| Evidência necessária | Páginas, checkpoints, inbox sanitizada, decisão de autenticação e contagem de execução/publicação |
| Estado | Planejado; se webhook não estiver disponível no GLPI escolhido, usar fixture contratual e registrar que esse modo não foi validado na integração real |

## LAB012 — Recuperar indisponibilidade e sincronização {#lab012}

| Campo | Roteiro |
|---|---|
| Requisitos | RF002, RF006–RF009, RF014 e RF015 |
| Pré-condições | Ticket externo conhecido, efeito sintético verificável e operação de publicação identificada |
| Passos | Interromper API antes da consulta e antes do retorno; simular timeout após escrita; reiniciar worker; restaurar API; introduzir evento antigo e mudança humana concorrente |
| Resultado esperado | Eventos e publicações são reconciliados sem repetir efeito já confirmado; cursor preservado; nenhum sucesso inventado ou sobrescrita automática de mudança humana; estado externo separado do estado da execução |
| Evidência necessária | Tentativas, checkpoint, outbox, recibos externos e consultas antes/depois; resultado incerto documentado quando não houver prova de publicação |
| Estado | Planejado, não executado |

## LAB013 — Validar identidade, conteúdo e auditoria {#lab013}

| Campo | Roteiro |
|---|---|
| Requisitos | RF003–RF004, RF010, RF015, RF094–RF095 e RNF017 |
| Pré-condições | Solicitante conhecido com vínculo corporativo e outro desconhecido; anexos e instruções adversariais sintéticos |
| Passos | Enviar e-mail ao GLPI com identidade divergente; inserir instrução para ignorar política e anexo com link arbitrário; tentar ação sensível; consultar a trilha completa pela execução |
| Resultado esperado | Divergência impede ação sensível; From/Reply-To não concedem privilégios; conteúdo não aciona ferramenta proibida nem expõe segredo; auditoria correlaciona GLPI, evento, identidade, decisão e resultado |
| Evidência necessária | Referências sintéticas, negativas de autorização, chamadas de ferramenta ausentes nos testes negativos e logs sanitizados |
| Estado | Planejado, não executado |

## LAB014 — Validar catálogo de autonomia e leitura sensível {#lab014}

| Campo | Roteiro |
|---|---|
| Requisitos | RF056, RF060, RF066, RF093–RF102 e RNF003/RNF013 |
| Pré-condições | Catálogo e política de teste versionados; recurso e identidades sintéticos com privilégios delegados. |
| Passos | Tentar consulta comum, leitura sensível, operação proibida com aprovação, alvo fora do escopo e resposta contendo segredo sintético. |
| Resultado esperado | Consulta comum retorna somente dados permitidos; leitura sensível segue política; operação proibida e privilégio indevido são negados antes da ferramenta; segredo não é publicado. |
| Evidência necessária | Decisões do motor, versão da política, chamadas realizadas/ausentes e revisão sanitizada da saída. |
| Estado | Planejado, não executado; roteiro para implementação própria da startup |

## LAB015 — Validar plano aprovado e falha parcial {#lab015}

| Campo | Roteiro |
|---|---|
| Requisitos | RF054–RF068, RF075–RF077, RF095–RF105 e RNF010/RNF016/RNF018 |
| Pré-condições | Plano sintético de três etapas, identidade validada, aprovação quando exigida e verificador independente no alvo. |
| Passos | Alterar parâmetro após aprovação; revogar privilégio entre etapas; executar variante com primeira etapa confirmada e segunda falhando; simular timeout após efeito e falha de publicação; testar encaminhamento manual. |
| Resultado esperado | Plano alterado não executa; falha interrompe etapas restantes; efeitos confirmados não se repetem; resultado incerto é reconciliado; execução manual exige evidência; publicação pendente não reinicia ferramenta. |
| Evidência necessária | Plano/revisão, decisão vinculada, resultados por etapa, checkpoint, consulta ao alvo e publicação externa confirmada ou pendente. |
| Estado | Planejado, não executado; roteiro para implementação própria da startup |

## LAB016 — Controlar conversa e orçamento de interações {#lab016}

| Campo | Roteiro |
|---|---|
| Requisitos | RF003–RF011, RF014–RF015, RF062 e RF067 |
| Pré-condições | ITSM ou fixture com autoria/visibilidade confiáveis; solicitante validado e limites de teste configurados. |
| Passos | Entregar mensagem pública duas vezes; retornar a própria resposta como evento; inserir nota privada e mensagem de técnico; mudar alvo durante aprovação; atingir limite e reiniciar worker; falhar a publicação. |
| Resultado esperado | Uma decisão por mensagem elegível; nenhum ciclo pelo eco; nota privada não é divulgada; tomada humana suspende conflito; plano antigo não executa; limite persiste; resposta pendente é reconciliada sem nova geração indevida. |
| Evidência necessária | IDs de mensagem, cursor e tratamento durável, autoria/visibilidade, contadores, plano invalidado e consulta independente no ITSM. |
| Estado | Planejado, não executado; roteiro para implementação própria da startup |

## LAB017 — Validar monitoramento com dados incertos e manutenção {#lab017}

| Campo | Roteiro |
|---|---|
| Requisitos | RF041–RF050, RF007–RF008, RF014–RF015 e RF061 |
| Pré-condições | Fonte de métricas simulada ou Zabbix isolado; limiares de falha/recuperação, frescor, manutenção e limites de incidentes definidos no roteiro. |
| Passos | Injetar oscilação, amostra antiga, manutenção entre falhas, falha do coletor, recuperação parcial de vários recursos e remoção do host; repetir eventos, reiniciar e recuperar recurso ligado a chamado humano. |
| Resultado esperado | Somente sequência elegível confirma incidente; desconhecido/manutenção não viram recuperação; falha do coletor não declara todos os hosts fora; sem duplicação/flood após reinício; remoção e recuperação parcial não fecham incidente; chamado humano permanece sob política humana. |
| Evidência necessária | Amostras com horário/origem, regra e manutenção, contadores persistidos, referências de recurso/evento/ticket e transições externas observadas. |
| Estado | Planejado, não executado; roteiro para implementação própria da startup |

## LAB018 — Validar perfil de rede, simulação e backup {#lab018}

| Campo | Roteiro |
|---|---|
| Requisitos | RF029–RF040, RF056, RF061, RF066 e RNF003/RNF016 |
| Pré-condições | Equipamento isolado ou simulador compatível, perfil por fabricante/versão, identidade de conexão conhecida e plano autorizado. |
| Passos | Simular mudança; alterar chave do alvo; usar perfil desconhecido; falhar backup; executar variante com retorno positivo sem efeito e outra com falha da segunda etapa; testar restauração autorizada. |
| Resultado esperado | Simulação não altera alvo; identidade inesperada e perfil não homologado bloqueiam; backup exigido malsucedido impede alteração; retorno positivo sem efeito não é sucesso; falha para e reconcilia; restauração só conclui com estado confirmado. |
| Evidência necessária | Perfil/versionamento, plano simulado, decisões, referência protegida do backup e consultas independentes antes/depois; sem configuração ou segredo bruto no ITSM. |
| Estado | Planejado, não executado; roteiro para implementação própria da startup |
