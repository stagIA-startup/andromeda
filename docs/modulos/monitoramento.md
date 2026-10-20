# Monitoramento

**Estado:** planejado, sem implantação comprovada. Cobertura: [RF041–RF050](../requisitos/funcionais/monitoramento.md#rf041).

O Zabbix é o serviço pretendido no laboratório. Coletas devem identificar origem, horário, valor e unidade. A ausência de amostra precisa ser distinguida de um valor saudável. Disponibilidade e desempenho exigem janelas de medição definidas.

## Fluxo de eventos

Uma regra identifica falha, gera alerta e pode criar chamado no ITSM externo pelo conector autorizado ou pela integração de monitoramento configurada. O registro oficial permanece nesse ITSM, vinculado ao evento. Reentregas não devem multiplicar chamados. Recuperação deve ser correlacionada ao incidente original conforme política ainda a validar.

IA pode propor hipóteses e correlacionar eventos; uma anomalia não comprova causa raiz. Ações de remediação passam pelo mesmo motor de políticas das solicitações humanas.

## Verificação planejada

Induzir falha de serviço no laboratório, observar alerta e chamado e restaurar o serviço. Comparar horários, identificadores e métricas. Limiares, deduplicação, severidades e fontes de coleta ainda precisam de definição.

## Regras determinísticas e uso da IA

Coleta, avaliação de frescor, identificação de manutenção, contagem de falhas e controle de abertura de incidentes devem ser determinísticos. Não é necessário consultar um modelo a cada ciclo de monitoramento. A IA pode apoiar o diagnóstico e propor investigação depois de um evento elegível, sempre com ferramentas autorizadas e dados identificados por origem/horário.

Essa divisão é uma proposta para reduzir decisões desnecessariamente variáveis e consumo de modelo; não significa que a integração Zabbix esteja implementada nem que a ausência de IA torne qualquer regra automaticamente correta.

## Estados de observação

| Estado | Critério proposto | Consequência para automação |
|---|---|---|
| Disponível | Amostra recente atende ao verificador configurado do recurso/serviço | Atualizar observação; recuperação exige a política específica abaixo |
| Indisponível | Amostras recentes falham segundo regra e janela configuradas | Contar confirmação e avaliar incidente após o limiar |
| Desconhecido | Amostra ausente, antiga, inválida ou observação sem confiabilidade | Não declarar saúde nem recuperação; registrar lacuna de observabilidade |
| Em manutenção | Janela de manutenção conhecida e vigente | Suspender novas decisões automáticas de incidente conforme política e registrar supressão |

Manter separadas a observação atual, a condição do incidente e a saúde do próprio coletor. Zabbix inacessível não comprova que todos os dispositivos falharam. Host removido ou desabilitado significa perda/retirada de monitoramento, não recuperação do serviço.

## Confirmação, oscilação e manutenção

Definir quantidade de falhas consecutivas e janela de observação antes de gerar incidente; exigir também critérios de recuperação sustentada, em vez de fechar por uma única amostra positiva. Limiares de falha/recuperação, idade máxima da amostra, orçamento de coleta e limite de incidentes novos são configurações propostas, ainda a validar por recurso e ambiente.

Estado desconhecido ou manutenção interrompe a sequência de amostras elegíveis; não contar observações separadas por essas lacunas como falhas consecutivas. Preservar referência e histórico de incidente já aberto. Ao sair de manutenção, exigir observações recentes e iniciar nova sequência de confirmação, sem encerrar o incidente só pela mudança de janela.

Uma verificação adicional, como conectividade a partir do laboratório, pode ajudar no diagnóstico se autorizada e adequada ao serviço. Registrar o ponto de observação. Responder a ping não comprova disponibilidade de aplicação, e falhar a ping não comprova sozinho indisponibilidade de todo o equipamento.

## Correlação, criação e recuperação

Identificar o recurso por organização, integração e ID estável na fonte de monitoramento; vincular evento e chamado externo por referências persistidas. Não associar automaticamente incidentes apenas porque o texto menciona nome ou IP semelhante. Ambiguidade exige triagem e não autoriza fundir ou encerrar atendimentos humanos.

Se a política habilitar criação automática, usar o conector ITSM autorizado e uma chave de operação durável. Reentrega não deve criar outro incidente. Limitar novos incidentes por janela/organização e consolidar eventos correlacionados sem perder os que aguardam processamento. Persistir contadores e referências para que reinício não cause uma nova onda de abertura.

Na recuperação, registrar as observações e sugerir/solicitar a transição permitida no ITSM. Fechamento automático só é elegível para incidente sob responsabilidade da automação, se a política do ITSM permitir, os verificadores do serviço estiverem satisfeitos e não houver pendência ou tomada humana. Chamado aberto ou assumido por pessoa deve receber atualização/encaminhamento, preservando a decisão do atendimento humano.

Se vários recursos estiverem ligados ao mesmo incidente, a recuperação de um não basta para concluir os demais. Remoção do host do inventário ou perda de permissão gera reconciliação/intervenção, nunca fechamento como sucesso.

## Falhas e evidências

Falha repetida do coletor pode gerar um único evento de observabilidade e, se configurado, um incidente separado via ITSM. Não abrir um chamado para cada host sem prova de falha. Indisponibilidade do ITSM mantém eventos e publicações pendentes; não apagar o vínculo nem repetir a remediação já confirmada.

As evidências incluem amostras com horário/origem, configuração versionada da regra, manutenção/supressão, contagem elegível, ID do recurso/evento, referência do incidente e confirmação das publicações. Registrar mudança de regra e motivo da transição, sem copiar segredos ou histórico bruto do cliente.

Ver [LAB017](../infraestrutura/cenarios.md#lab017) para os testes planejados de oscilação, dados antigos, manutenção, múltiplos recursos, falha do coletor e recuperação sem fechamento indevido.
