# MVP proposto

Recorte candidato para validação pela equipe da startup. **Não aprovado nem implementado.** Must no backlog é uma sugestão de essencialidade, não promessa de que todo Must estará no primeiro incremento.

## Demonstração vertical candidata

O funcionário abre chamado no GLPI ou envia e-mail sintético à caixa local coletada por ele. O conector ITSM consulta o ticket pela API, normaliza dados e identifica o solicitante. O backend deduplica eventos e persiste somente a referência externa e o estado da automação. O orquestrador interpreta pedido de criação ou consulta de usuário, seleciona agente de identidades, aplica política, aguarda aprovação quando necessária, revalida e executa na OU de laboratório.

Confirmar o efeito por consulta independente, registrar auditoria e publicar o resultado no mesmo ticket do GLPI. O funcionário acompanha resposta e status nesse ITSM. O painel da startup é destinado à supervisão de agentes, execuções, integrações, auditorias e aprovações.

Começar com polling paginado e recuperação de checkpoint; validar webhook quando disponível e configurado na versão escolhida. Dois adaptadores simulados verificam a independência do contrato em relação ao fornecedor, sem declarar suporte real ao segundo ITSM. Ver [roteiro de e-mail e GLPI](../infraestrutura/email-testes.md).

Requisitos centrais: RF001–RF008, RF010–RF011, RF014–RF017, RF025, RF028, RF051–RF053, RF056–RF063, RF066–RF067, RF069, RF071, RF073–RF076, RF084 e controles de segurança e auditoria aplicáveis. O detalhamento e a prioridade estão na [matriz](../requisitos/matriz-rastreabilidade.md).

## Critérios de avaliação propostos

Demonstrar efeito único e verificado; referência ao ticket oficial; recusa por identidade ou permissão inválida; rejeição sem execução; outro chamado avançando durante espera; conteúdo malicioso sem autoridade; recuperação após API indisponível e atualização confirmada no GLPI. A falha de publicação não deve repetir a operação já concluída. Testar sincronização sem sobrescrever alteração humana e intervenção após resultado incerto. Revisar o recorte e seus controles com a Definition of Done antes de declarar conclusão.

## Fora do primeiro recorte candidato

GPO, alterações disruptivas de rede, correlação avançada, cooperação complexa, cobrança, planos e multiempresa comercial. Diagnóstico somente de leitura e monitoramento podem ser incrementos posteriores, mediante evidência e capacidade da equipe.

## Limite de produto

A [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md) define que não será construído um ITSM próprio completo. Abertura, histórico oficial, SLA, canais do funcionário e notificações permanecem no ITSM da empresa. Recebimento direto de e-mail pela plataforma fica fora do MVP; futuras alternativas exigem nova avaliação.

GLPI é a integração externa candidata do laboratório. Zammad, Jira Service Management, ServiceNow e outros sistemas são expansões propostas sem conectores implementados declarados.
