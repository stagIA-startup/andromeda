# Multiempresa e SaaS

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF115 — Cadastrar organizações clientes](#rf115) | Could | Proposto |
| [RF116 — Isolar dados e configurações por organização](#rf116) | Could | Proposto |
| [RF117 — Gerenciar administradores por organização](#rf117) | Could | Proposto |
| [RF118 — Configurar integrações por organização](#rf118) | Could | Proposto |
| [RF119 — Definir limites por plano](#rf119) | Could | Proposto |
| [RF120 — Registrar consumo por organização](#rf120) | Could | Proposto |
| [RF121 — Habilitar módulos contratados](#rf121) | Could | Proposto |
| [RF122 — Gerar relatórios de consumo por cliente](#rf122) | Could | Proposto |


## RF115 — Cadastrar organizações clientes {#rf115}

- **Descrição:** Cadastrar organizações clientes no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** Organização cadastrada recebe identificador único e configurações próprias recuperáveis.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “cadastrar organizações clientes”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** Sem dependência funcional direta identificada; infraestrutura de teste necessária.

## RF116 — Isolar dados e configurações por organização {#rf116}

- **Descrição:** Isolar dados e configurações por organização no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** A identidade da organização A não lê nem altera dados de B por API, busca, fila, cache ou exportação.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “isolar dados e configurações por organização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF115](#rf115)

## RF117 — Gerenciar administradores por organização {#rf117}

- **Descrição:** Gerenciar administradores por organização no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** Administrador de uma organização não consegue atribuir papéis administrativos em outra.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerenciar administradores por organização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF115](#rf115), [RF093](seguranca.md#rf093)

## RF118 — Configurar integrações por organização {#rf118}

- **Descrição:** Configurar integrações por organização no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** Uma integração configurada em A não é utilizada por tarefa de B; ausência de integração própria gera erro explícito.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar integrações por organização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF115](#rf115), [RF082](painel.md#rf082)

## RF119 — Definir limites por plano {#rf119}

- **Descrição:** Definir limites por plano no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** Consumo acima do limite do plano é bloqueado ou encaminhado conforme política previamente configurada, sem cobrança implícita.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “definir limites por plano”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF115](#rf115)

## RF120 — Registrar consumo por organização {#rf120}

- **Descrição:** Registrar consumo por organização no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** Eventos de uso ficam vinculados à organização correta e reentrega não duplica contabilização.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar consumo por organização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF115](#rf115)

## RF121 — Habilitar módulos contratados {#rf121}

- **Descrição:** Habilitar módulos contratados no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** Módulo não contratado não pode ser acionado pela API nem por agentes, mesmo com acesso direto ao endpoint.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “habilitar módulos contratados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF115](#rf115), [RF119](#rf119)

## RF122 — Gerar relatórios de consumo por cliente {#rf122}

- **Descrição:** Gerar relatórios de consumo por cliente no contexto de multiempresa e saas, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Duas organizações de teste, identidades separadas e políticas e integrações independentes.
- **Critérios de aceitação:** Relatório de consumo de uma organização coincide com seus eventos e não inclui dados de outro cliente.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerar relatórios de consumo por cliente”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF120](#rf120)
