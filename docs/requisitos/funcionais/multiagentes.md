# Orquestração multiagente

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF051 — Interpretar solicitações em linguagem natural](#rf051) | Must | Proposto |
| [RF052 — Identificar intenção e tarefa solicitada](#rf052) | Must | Proposto |
| [RF053 — Selecionar agente especializado](#rf053) | Must | Proposto |
| [RF054 — Permitir cooperação entre agentes](#rf054) | Could | Proposto |
| [RF055 — Dividir solicitações complexas em subtarefas](#rf055) | Could | Proposto |
| [RF056 — Validar permissões antes de cada execução](#rf056) | Must | Proposto |
| [RF057 — Solicitar aprovação humana para operações restritas](#rf057) | Must | Proposto |
| [RF058 — Suspender execuções enquanto aguardam aprovação](#rf058) | Must | Proposto |
| [RF059 — Retomar execuções após autorização válida](#rf059) | Must | Proposto |
| [RF060 — Executar tarefas por ferramentas e integrações autorizadas](#rf060) | Must | Proposto |
| [RF061 — Verificar resultados das operações](#rf061) | Must | Proposto |
| [RF062 — Encaminhar tarefas não resolvidas para atendimento humano](#rf062) | Must | Proposto |
| [RF063 — Registrar decisões, ferramentas utilizadas e resultados](#rf063) | Must | Proposto |
| [RF064 — Configurar agentes especializados](#rf064) | Should | Proposto |
| [RF065 — Habilitar ou desabilitar agentes](#rf065) | Should | Proposto |
| [RF066 — Impedir operações fora das permissões](#rf066) | Must | Proposto |
| [RF067 — Interromper ou cancelar execuções](#rf067) | Must | Proposto |
| [RF068 — Configurar tentativas e recuperação de falhas](#rf068) | Should | Proposto |


## RF051 — Interpretar solicitações em linguagem natural {#rf051}

- **Descrição:** Interpretar solicitações em linguagem natural no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Uma solicitação do conjunto de teste resulta em interpretação registrada; conteúdo ambíguo pede esclarecimento.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “interpretar solicitações em linguagem natural”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF052 — Identificar intenção e tarefa solicitada {#rf052}

- **Descrição:** Identificar intenção e tarefa solicitada no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Intenção e tarefa extraídas correspondem ao rótulo do teste ou seguem para tratamento humano se incertas.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “identificar intenção e tarefa solicitada”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF053 — Selecionar agente especializado {#rf053}

- **Descrição:** Selecionar agente especializado no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** O agente escolhido tem capacidade e habilitação para a tarefa; ausência de candidato impede execução automática.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “selecionar agente especializado”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF054 — Permitir cooperação entre agentes {#rf054}

- **Descrição:** Permitir cooperação entre agentes no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Uma tarefa com dois agentes registra entradas, saídas e responsabilidades sem compartilhar credenciais entre eles.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “permitir cooperação entre agentes”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF055 — Dividir solicitações complexas em subtarefas {#rf055}

- **Descrição:** Dividir solicitações complexas em subtarefas no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Subtarefas possuem identificadores e dependências; falha de pré-requisito impede etapas dependentes.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “dividir solicitações complexas em subtarefas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF056 — Validar permissões antes de cada execução {#rf056}

- **Descrição:** Validar permissões antes de cada execução no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Cada chamada de ferramenta consulta política vigente; revogação entre etapas bloqueia a próxima chamada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “validar permissões antes de cada execução”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF093](seguranca.md#rf093), [RF095](seguranca.md#rf095)

## RF057 — Solicitar aprovação humana para operações restritas {#rf057}

- **Descrição:** Solicitar aprovação humana para operações restritas no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Ação restrita produz pedido de aprovação com operação, solicitante e alvo explícitos.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “solicitar aprovação humana para operações restritas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF096](seguranca.md#rf096), [RF097](seguranca.md#rf097)

## RF058 — Suspender execuções enquanto aguardam aprovação {#rf058}

- **Descrição:** Suspender execuções enquanto aguardam aprovação no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** A tarefa pendente persiste seu ponto de retomada e libera o worker para outro chamado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “suspender execuções enquanto aguardam aprovação”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF057](#rf057)

## RF059 — Retomar execuções após autorização válida {#rf059}

- **Descrição:** Retomar execuções após autorização válida no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** A retomada revalida política e autorização; autorização expirada ou fora do escopo impede execução.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “retomar execuções após autorização válida”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF058](#rf058), [RF102](seguranca.md#rf102)

## RF060 — Executar tarefas por ferramentas e integrações autorizadas {#rf060}

- **Descrição:** Executar tarefas por ferramentas e integrações autorizadas no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** O executor aceita apenas ferramenta e parâmetros permitidos e registra resultado; ferramenta desconhecida é recusada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “executar tarefas por ferramentas e integrações autorizadas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF061 — Verificar resultados das operações {#rf061}

- **Descrição:** Verificar resultados das operações no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Uma leitura independente confirma o efeito esperado; retorno positivo da ferramenta sem efeito é tratado como falha.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “verificar resultados das operações”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF060](#rf060)

## RF062 — Encaminhar tarefas não resolvidas para atendimento humano {#rf062}

- **Descrição:** Encaminhar tarefas não resolvidas para atendimento humano no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Tarefa não resolvida chega à fila humana com contexto, erro e histórico, sem perder o chamado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “encaminhar tarefas não resolvidas para atendimento humano”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF063 — Registrar decisões, ferramentas utilizadas e resultados {#rf063}

- **Descrição:** Registrar decisões, ferramentas utilizadas e resultados no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** O registro contém decisão resumida, versão do agente, ferramenta e resultado sanitizado, sem raciocínio interno privado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar decisões, ferramentas utilizadas e resultados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF064 — Configurar agentes especializados {#rf064}

- **Descrição:** Configurar agentes especializados no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Configuração válida de agente pode ser consultada com versão; configuração incompatível é rejeitada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar agentes especializados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF065 — Habilitar ou desabilitar agentes {#rf065}

- **Descrição:** Habilitar ou desabilitar agentes no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Agente desabilitado não recebe novas tarefas; tarefas em curso seguem política explícita de interrupção.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “habilitar ou desabilitar agentes”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF066 — Impedir operações fora das permissões {#rf066}

- **Descrição:** Impedir operações fora das permissões no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Uma tentativa fora das permissões é negada antes da chamada externa e gera evento de auditoria.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “impedir operações fora das permissões”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF056](#rf056)

## RF067 — Interromper ou cancelar execuções {#rf067}

- **Descrição:** Interromper ou cancelar execuções no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Cancelamento impede etapas ainda não iniciadas e registra limites para operação externa já em curso.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “interromper ou cancelar execuções”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF068 — Configurar tentativas e recuperação de falhas {#rf068}

- **Descrição:** Configurar tentativas e recuperação de falhas no contexto de orquestração multiagente, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Agentes e ferramentas de teste registrados; políticas carregadas; tarefa com identificador persistido.
- **Critérios de aceitação:** Falha transitória respeita o limite de tentativas; falha permanente encerra novas tentativas e aciona tratamento humano.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar tentativas e recuperação de falhas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)
