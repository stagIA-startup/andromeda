# Casos de uso

Casos **propostos**, com testes planejados e sem evidências de execução. Os critérios específicos permanecem nos [requisitos funcionais](funcionais.md).

## UC001 — Receber e automatizar chamado externo

**Atores:** funcionário, ITSM existente, conector e plataforma. **Pré-condições:** integração autenticada, chamado externo e solicitante identificáveis; coleta de e-mail configurada no ITSM quando esse canal for usado.

1. O funcionário abre chamado no ITSM ou envia e-mail de suporte, coletado pelo próprio ITSM.
2. O ITSM mantém o registro oficial e entrega webhook ou é consultado periodicamente pelo conector.
3. Backend persiste/deduplica o evento, normaliza dados e valida a identidade do solicitante.
4. Orquestrador seleciona agente; política decide ferramentas e aprovações necessárias.
5. Após autorização e verificação do efeito, a plataforma publica resposta e transição permitida no mesmo ITSM.
6. O funcionário acompanha a resposta e o estado no sistema já utilizado pela empresa.

**Alternativas:** webhook inválido é recusado; indisponibilidade da API preserva checkpoint e publicação pendente; baixa confiança ou identidade divergente exige intervenção humana. Reentrega não duplica efeito; instruções maliciosas em texto/anexo não alteram política. **Pós-condição:** registro oficial atualizado ou pendência explícita, com execução e auditoria locais correlacionadas.

**Vínculos:** [RF001–RF015](funcionais/chamados.md#rf001), RN005, RN008 e [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md).

## UC002 — Criar usuário no Active Directory

**Atores:** solicitante, agente de identidades, administrador quando exigido e executor. **Pré-condições:** domínio isolado, OU permitida, identidade técnica delegada e política carregada.

1. O solicitante abre chamado no ITSM existente com os atributos necessários; o conector associa o ID externo à execução.
2. O agente propõe criação na OU permitida.
3. O motor valida solicitante, executor, operação e alvo.
4. Se necessário, o fluxo segue UC003 antes de executar.
5. O executor cria a conta e a verificação consulta o diretório independentemente.
6. A plataforma registra a execução e publica o resultado no chamado externo pelo conector.

**Alternativas:** conta existente exige reconciliação, sem criação duplicada; OU não autorizada bloqueia execução; timeout exige consulta antes de retentativa; falha encaminha ao humano. **Pós-condição:** uma conta com atributos esperados, ou execução interrompida e estado externo explicitamente informado.

**Vínculos:** [RF016](funcionais/identidades.md#rf016), [RF017](funcionais/identidades.md#rf017), [RF028](funcionais/identidades.md#rf028), [RF056–RF063](funcionais/multiagentes.md#rf056), RN001–RN003 e RN009–RN010.

## UC003 — Decidir operação restrita

**Atores:** motor de políticas, administrador elegível e orquestrador. **Pré-condições:** pedido persistido com solicitante, alvo, operação e parâmetros.

1. O motor identifica necessidade de aprovação e persiste checkpoint.
2. A plataforma notifica o administrador e libera o worker para outros chamados.
3. O administrador autenticado consulta o pedido e aprova ou rejeita, com justificativa quando exigida.
4. A decisão é persistida e auditada.
5. Se aprovada, a retomada revalida política, identidade, validade e correspondência de escopo antes de executar.

**Alternativas:** rejeição não executa; ausência de resposta mantém espera ou segue política de expiração ainda a definir; revogação, cancelamento ou mudança de parâmetros impedem retomada com a aprovação anterior. Decisões concorrentes não geram dois efeitos. **Pós-condição:** decisão rastreável e nenhuma execução sem autorização válida.

**Vínculos:** [RF025](funcionais/identidades.md#rf025), [RF057–RF059](funcionais/multiagentes.md#rf057), [RF074–RF076](funcionais/painel.md#rf074), [RF095–RF102](funcionais/seguranca.md#rf095), RN001–RN007.

## UC004 — Diagnosticar equipamento de rede

**Atores:** técnico, agente de rede e executor. **Pré-condições:** dispositivo isolado cadastrado, integração autorizada e lista de diagnósticos permitidos.

1. O chamado identifica equipamento e sintoma.
2. O agente propõe consulta ou diagnóstico permitido.
3. O executor revalida autorização e consulta o dispositivo.
4. O resultado sanitizado é registrado com horário e origem.
5. O agente responde com observações e limites do diagnóstico.

**Alternativas:** equipamento inacessível gera estado desconhecido ou indisponível; comando fora da lista é negado; proposta de alteração exige nova avaliação e UC003 quando restrita. **Pós-condição:** observação rastreável ou falha encaminhada, sem alteração indevida.

**Vínculos:** [RF029–RF032](funcionais/rede.md#rf029), [RF036–RF039](funcionais/rede.md#rf036), RN005–RN009.

## UC005 — Tratar evento de monitoramento

**Atores:** Zabbix, integração, orquestrador e técnico. **Pré-condições:** evento sintético conhecido e regra configurada.

1. A integração autentica e recebe o evento.
2. A plataforma correlaciona e deduplica a ocorrência.
3. Um chamado é criado no ITSM externo por integração autorizada quando a regra prevê atendimento.
4. O agente consulta métricas autorizadas e propõe diagnóstico.
5. O resultado e a recuperação observada ficam ligados ao incidente.

**Alternativas:** reentrega não abre outro chamado; amostra ausente não significa saúde; indisponibilidade da coleta impede afirmar resolução; remediação restrita segue UC003. **Pós-condição:** evento, chamado e diagnóstico correlacionados ou falha explícita.

**Vínculos:** [RF041–RF050](funcionais/monitoramento.md#rf041), RN005, RN008 e RN010.

## UC006 — Assumir falha e consultar auditoria

**Atores:** técnico e administrador autorizado. **Pré-condições:** execução com falha ou resultado incerto e histórico preservado.

1. O fluxo suspende novas etapas dependentes e encaminha contexto ao técnico.
2. O técnico consulta erros, tentativas e estado verificado do alvo.
3. O técnico assume o atendimento no ITSM externo; a plataforma suspende a automação conflitante.
4. O operador autorizado recupera a trilha por identificador e registra o tratamento.

**Alternativas:** acesso sem permissão é negado; ferramenta já em execução pode exigir reconciliação externa; logs indisponíveis não autorizam declarar sucesso. **Pós-condição:** responsável humano identificado e histórico preservado.

**Vínculos:** [RF011](funcionais/chamados.md#rf011), [RF062](funcionais/multiagentes.md#rf062), [RF067–RF068](funcionais/multiagentes.md#rf067), [RF084–RF085](funcionais/painel.md#rf084), [RF103–RF106](funcionais/auditoria.md#rf103), RN005 e RN008–RN009.
