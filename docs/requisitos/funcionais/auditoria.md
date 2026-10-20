# Auditoria e relatórios

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF103 — Registrar eventos do ciclo de vida dos chamados](#rf103) | Must | Proposto |
| [RF104 — Registrar ações dos agentes](#rf104) | Must | Proposto |
| [RF105 — Registrar aprovações, rejeições e justificativas](#rf105) | Must | Proposto |
| [RF106 — Pesquisar registros de auditoria](#rf106) | Should | Proposto |
| [RF107 — Gerar relatórios de chamados automatizados](#rf107) | Should | Proposto |
| [RF108 — Gerar relatórios de encaminhamento humano](#rf108) | Should | Proposto |
| [RF109 — Calcular tempo médio de atendimento e resolução](#rf109) | Should | Proposto |
| [RF110 — Calcular taxa de sucesso das automações](#rf110) | Should | Proposto |
| [RF111 — Estimar tempo economizado](#rf111) | Could | Proposto |
| [RF112 — Notificar novas solicitações de aprovação](#rf112) | Must | Proposto |
| [RF113 — Notificar falhas críticas](#rf113) | Must | Proposto |
| [RF114 — Exportar relatórios e registros](#rf114) | Should | Proposto |


## RF103 — Registrar eventos do ciclo de vida dos chamados {#rf103}

- **Descrição:** Registrar eventos do ciclo de vida dos chamados no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Cada transição do chamado gera evento com identificador, ator, horário e estados anterior e posterior.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar eventos do ciclo de vida dos chamados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF104 — Registrar ações dos agentes {#rf104}

- **Descrição:** Registrar ações dos agentes no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Cada ação do agente possui identificação da execução, ferramenta e resultado sanitizado correlacionáveis.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar ações dos agentes”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF105 — Registrar aprovações, rejeições e justificativas {#rf105}

- **Descrição:** Registrar aprovações, rejeições e justificativas no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Pedidos aprovados e rejeitados preservam decisão, aprovador e justificativa aplicável na consulta histórica.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar aprovações, rejeições e justificativas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF106 — Pesquisar registros de auditoria {#rf106}

- **Descrição:** Pesquisar registros de auditoria no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Filtros de período, ator e execução recuperam somente os eventos correspondentes e autorizados.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “pesquisar registros de auditoria”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF107 — Gerar relatórios de chamados automatizados {#rf107}

- **Descrição:** Gerar relatórios de chamados automatizados no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Relatório identifica chamados concluídos por automação e explicita a regra de contagem sobre o período.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerar relatórios de chamados automatizados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF108 — Gerar relatórios de encaminhamento humano {#rf108}

- **Descrição:** Gerar relatórios de encaminhamento humano no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Relatório identifica encaminhamentos humanos sem contabilizar o mesmo evento repetidamente.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerar relatórios de encaminhamento humano”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF109 — Calcular tempo médio de atendimento e resolução {#rf109}

- **Descrição:** Calcular tempo médio de atendimento e resolução no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Tempos médios calculados coincidem com intervalos conhecidos e explicitam tratamento de chamados reabertos.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “calcular tempo médio de atendimento e resolução”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF110 — Calcular taxa de sucesso das automações {#rf110}

- **Descrição:** Calcular taxa de sucesso das automações no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Taxa de sucesso coincide com o conjunto conhecido e explicita numerador, denominador e exclusões.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “calcular taxa de sucesso das automações”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF111 — Estimar tempo economizado {#rf111}

- **Descrição:** Estimar tempo economizado no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Estimativa usa linha de base humana documentada e informa hipótese e incerteza, sem confundir estimativa com medição.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “estimar tempo economizado”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF112 — Notificar novas solicitações de aprovação {#rf112}

- **Descrição:** Notificar novas solicitações de aprovação no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Novo pedido gera notificação ao aprovador elegível com link para decisão autenticada, sem autorizar pelo aviso.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “notificar novas solicitações de aprovação”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF113 — Notificar falhas críticas {#rf113}

- **Descrição:** Notificar falhas críticas no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Falha classificada como crítica gera aviso ao responsável com identificador da execução e erro sanitizado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “notificar falhas críticas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)

## RF114 — Exportar relatórios e registros {#rf114}

- **Descrição:** Exportar relatórios e registros no contexto de auditoria e relatórios, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Eventos sintéticos correlacionados e conjunto de resultados esperados; operador com acesso ao escopo consultado.
- **Critérios de aceitação:** Exportação contém apenas período e escopo autorizados, mascara dados sensíveis e registra solicitante.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “exportar relatórios e registros”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF103](#rf103)
