# Escopo

## Contexto estabelecido

Documentar automação integrada a ITSM externos, identidades no Active Directory, rede, monitoramento, agentes, painel e segurança. A aprovação de operações restritas, a continuidade de outros chamados durante a espera e o registro das ações fazem parte do fluxo solicitado.

## Recorte candidato de laboratório

Receber chamado criado no GLPI, inclusive por coleta de e-mail sintético local, normalizar pelo conector ITSM, validar identidade, classificar intenção, selecionar agente, consultar política, solicitar aprovação quando exigida, criar ou consultar usuário em OU isolada, verificar resultado e responder com histórico. Diagnósticos de rede somente de leitura são candidatos a uma segunda demonstração.

## Expansões propostas

GPO, alterações e restaurações de rede, correlação avançada de eventos, cooperação entre agentes, planos comerciais e multiempresa continuam no backlog, sem promessa de entrega no MVP.

## Limite de produto confirmado

O ITSM externo é a fonte oficial do atendimento. A plataforma mantém estado de execução, aprovações e auditoria e atualiza o chamado original por adaptadores. Haverá frontend administrativo próprio, com os chamados em processamento pela IA, sua classificação, agentes, etapas e pedidos de autorização. O administrador decide nesse painel as operações que exigem aprovação humana. A abertura do chamado pelo funcionário, o registro oficial, o SLA e suas notificações continuam no ITSM. Integração direta com e-mail pode ser estudada no futuro; o caminho principal é a coleta pelo ITSM da empresa.

## Fora desta entrega documental

Não há implementação de backend, frontend ou agentes; provisionamento real do laboratório; ou certificação de segurança e conformidade. A documentação descreve essas capacidades como propostas. A publicação deste portal de documentação está configurada via GitHub Actions para o GitHub Pages.

Consulte o [MVP](../produto/mvp.md) para o recorte e o [roadmap](../desenvolvimento/roadmap.md) para os critérios de passagem.
