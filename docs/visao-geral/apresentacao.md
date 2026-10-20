# Apresentação

Andromeda é o repositório de documentação de uma plataforma de automação inteligente de TI com IA, integrada aos sistemas ITSM existentes nas empresas. Agentes especializados apoiariam equipes de suporte na análise de chamados, administração de identidades, diagnóstico de rede e monitoramento.

A ideia surgiu de um TCC, mas a startup é uma iniciativa independente, voltada ao desenvolvimento de um produto SaaS B2B. A plataforma será construída com código próprio, sem reutilizar código do trabalho acadêmico.

## Atendimento integrado

A plataforma não substitui GLPI, Zammad, Jira Service Management, ServiceNow ou outros ITSM. Esses conectores são propostas. O funcionário abre chamado no sistema atual ou envia e-mail para a caixa coletada pelo próprio ITSM, quando disponível/configurado. Webhook ou consulta periódica entrega o contexto ao backend; após normalização, validação de identidade, políticas e execução controlada, o resultado volta ao registro oficial.

O painel administrativo supervisiona agentes, execuções, integrações, auditorias e aprovações. A plataforma mantém esse estado interno; conteúdo, status, SLA e histórico de atendimento continuam oficiais no ITSM. Ver [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md).

## Estado conhecido

Este repositório contém a especificação da plataforma da startup. A implementação própria deverá validar os fluxos de chamados, identidades e rede no laboratório e vincular evidências aos requisitos. Relatos de protótipos anteriores não representam código a incorporar ao produto.

O nome Andromeda identifica este repositório; os demais nomes astronômicos também são identificadores internos, conforme [organização proposta](../desenvolvimento/repositorios.md).
