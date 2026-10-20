# Integrações

A plataforma automatiza atendimento em sistemas existentes. O ITSM externo é a fonte oficial dos chamados, conforme a [ADR-001](decisoes/001-integracao-itsm.md). Todas as integrações desta página são **propostas**, sem conectividade comprovada neste repositório.

## Sistemas ITSM candidatos

| Sistema | Papel proposto | Validação necessária |
|---|---|---|
| GLPI | ITSM externo do laboratório e primeiro conector candidato | Versão/API, credenciais técnicas, coletor de e-mail, polling e webhook quando suportado/configurado |
| Zammad | Alternativa usada por empresas clientes | API, autenticação, eventos, anexos, estados e limites |
| Jira Service Management | Alternativa usada por empresas clientes | API e permissões do ambiente escolhido, tipos de atendimento e transições |
| ServiceNow | Alternativa usada por empresas clientes | API, identidade técnica, tabelas/fluxos autorizados e limites |
| Outros sistemas | Conectores adicionais quando houver API ou integração adequada | Capacidade de ler e atualizar com identidade, rastreabilidade e segurança |

A lista não declara suporte pronto nem equivalência automática de capacidades. Cada adaptador implementa o [contrato interno comum](adaptadores-itsm.md) e informa capacidades indisponíveis explicitamente.

## Canais de entrada e retorno

O funcionário abre chamado na ferramenta da empresa ou envia e-mail à caixa corporativa, como `chamado@empresa.com.br`. Quando configurado, o próprio ITSM coleta o e-mail e cria o chamado. A plataforma recebe webhook ou consulta a API, normaliza dados, automatiza sob política e publica o resultado no mesmo registro externo.

Recebimento direto de e-mail pela IA é alternativa futura, fora do fluxo principal e do MVP. Não requer acesso da plataforma à caixa corporativa para funcionar. As notificações ao funcionário são responsabilidade do ITSM; o painel próprio comunica decisões e falhas aos administradores.

## Demais fronteiras

| Sistema | Capacidade pretendida | Verificação no laboratório | Pendente |
|---|---|---|---|
| Active Directory | Consultar e administrar identidades autorizadas | Consulta independente confirma mudança na OU de teste | Protocolo, delegação, atributos e política de senha |
| Equipamentos de rede | Consultar estado, diagnosticar e futuramente alterar | Comparar estado antes/depois no dispositivo isolado | Fabricantes, protocolos e lista de comandos |
| Zabbix | Receber eventos e consultar métricas; solicitar incidente no ITSM pelo conector | Evento sintético correlacionado ao chamado externo | Versão, API e deduplicação |
| Provedor de IA | Interpretar e planejar | Testes rotulados e registro de consumo | Modelo, hospedagem, política de dados e orçamento |
| Identidade corporativa | Validar identidade e escopo do solicitante e autenticar administradores | Correspondência de identidade e recusa de vínculo inválido | Provedor, protocolo e política de verificação |

## Regras de fronteira

Autenticar eventos externos, validar esquema e tamanho e usar identificadores de integração, evento e chamado externo. Credenciais ficam no conector/executor por referência, nunca nos prompts. Consulta de anexos respeita visibilidade e não segue URLs arbitrárias presentes no conteúdo.

Falhas de autenticação, permissão, conectividade, limite de uso, conflito e escrita incerta são distintas. Persistir checkpoint e operações pendentes permite recuperação. A sincronização deve preservar mudanças humanas e impedir ciclos de atualização; ver [recuperação e estados](adaptadores-itsm.md#sincronizacao-e-fonte-oficial).
