# Auditoria

**Proposta:** trilha correlacionada de chamados, decisões e alterações. Cobertura: [RF103–RF114](../requisitos/funcionais/auditoria.md#rf103) e [RNF004](../requisitos/nao-funcionais.md#rnf004).

## Conteúdo esperado

Registrar organização, integração, ID do chamado externo, evento e execução, ator e identidade executora, organização quando aplicável, operação, alvo, decisão de política, aprovação, ferramenta, horário e resultado. Preservar versões de configuração relevantes e resumo da decisão do agente, sem armazenar raciocínio interno privado.

Não armazenar senhas, tokens, valores de segredos ou saídas brutas com dados sensíveis. Restringir consultas e exportações. Retenção e tratamento de dados pessoais precisam de política validada antes do uso com dados reais.

A trilha local descreve a automação, seus eventos de integração e tentativas; o histórico oficial de atendimento permanece no ITSM. Correlacionar também resposta ou transição externa confirmada e estado de publicação pendente, sem registrar sucesso apenas por tentativa de envio.

## Integridade e indisponibilidade

Identidades de aplicação não devem reescrever eventos anteriores. O mecanismo de proteção ainda será escolhido. Falha no registro de uma operação crítica exige preservação durável alternativa ou bloqueio seguro; a decisão deve ser documentada e testada.

## Verificação planejada

Reconstruir uma execução completa pelo seu identificador, testar consulta sem privilégio e tentativa de alteração de registro. Comparar relatórios com conjunto sintético conhecido. Não há logs reais nem evidências de integridade nesta entrega.
