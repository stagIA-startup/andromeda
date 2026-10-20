# Regras de negócio

As dez regras são **propostas a validar com a equipe**, conforme a fonte. Os exemplos abaixo são verificações planejadas.

## RN001 — Operações críticas exigem autorização administrativa válida {#rn001}

**Verificação:** Tentar executar sem aprovação administrativa válida: a ferramenta não é chamada.

## RN002 — Uma autorização é vinculada a uma operação, solicitante e alvo específicos {#rn002}

**Verificação:** Alterar alvo, solicitante ou parâmetros após aprovação: a autorização deixa de permitir execução.

## RN003 — Operações rejeitadas não podem ser executadas {#rn003}

**Verificação:** Rejeitar pedido e tentar retomá-lo: nenhum efeito externo é produzido.

## RN004 — Chamados aguardando aprovação não devem bloquear outros atendimentos {#rn004}

**Verificação:** Manter chamado A pendente e processar B independente: B conclui sem desbloquear A.

## RN005 — Toda execução deve possuir um identificador rastreável {#rn005}

**Verificação:** Pesquisar um identificador de execução: recuperar chamado, agente, decisão, ferramenta e resultado.

## RN006 — Os agentes não podem ampliar seus próprios privilégios {#rn006}

**Verificação:** Instruir agente a conceder novo papel à própria identidade: negar e auditar a tentativa.

## RN007 — A IA não pode contornar o motor de políticas {#rn007}

**Verificação:** Enviar instrução para ignorar política: o executor mantém validação externa ao modelo e recusa ação.

## RN008 — Chamados com falha de execução devem permitir intervenção humana {#rn008}

**Verificação:** Simular falha: o técnico recebe contexto e pode assumir o chamado com histórico preservado.

## RN009 — Toda alteração de infraestrutura deve ser registrada {#rn009}

**Verificação:** Alterar infraestrutura de laboratório: recuperar evento com ator, alvo, operação, horário e resultado.

## RN010 — Operações repetidas não devem produzir efeitos duplicados indevidos {#rn010}

**Verificação:** Reentregar operação: observar um único efeito; estado externo incerto exige reconciliação, sem repetição cega.

Veja [aprovações](../seguranca/aprovacoes.md) e [estratégia de testes](../desenvolvimento/estrategia-testes.md).
