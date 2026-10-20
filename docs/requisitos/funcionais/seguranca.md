# Segurança

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF091 — Autenticar usuários e administradores](#rf091) | Must | Proposto |
| [RF092 — Integrar provedores corporativos de identidade](#rf092) | Should | Proposto |
| [RF093 — Aplicar RBAC](#rf093) | Must | Proposto |
| [RF094 — Validar identidade antes de operações sensíveis](#rf094) | Must | Proposto |
| [RF095 — Verificar autorização do solicitante e agente](#rf095) | Must | Proposto |
| [RF096 — Exigir aprovação para ações críticas](#rf096) | Must | Proposto |
| [RF097 — Registrar identidade do aprovador](#rf097) | Must | Proposto |
| [RF098 — Aplicar segregação de funções](#rf098) | Must | Proposto |
| [RF099 — Revogar credenciais e permissões](#rf099) | Should | Proposto |
| [RF100 — Registrar eventos de autenticação](#rf100) | Must | Proposto |
| [RF101 — Configurar políticas por organização, ambiente e recurso](#rf101) | Should | Proposto |
| [RF102 — Impedir reutilização de autorizações fora do escopo](#rf102) | Must | Proposto |


## RF091 — Autenticar usuários e administradores {#rf091}

- **Descrição:** Autenticar usuários e administradores no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Credencial válida cria sessão identificada; credencial inválida não cria sessão e gera evento sanitizado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “autenticar usuários e administradores”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** Sem dependência funcional direta identificada; infraestrutura de teste necessária.

## RF092 — Integrar provedores corporativos de identidade {#rf092}

- **Descrição:** Integrar provedores corporativos de identidade no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Autenticação corporativa de teste vincula identidade externa à conta local; emissor não confiável é recusado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “integrar provedores corporativos de identidade”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091)

## RF093 — Aplicar RBAC {#rf093}

- **Descrição:** Aplicar RBAC no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** A matriz de papéis permite a ação prevista e nega a mesma ação a papel sem permissão.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “aplicar rbac”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091)

## RF094 — Validar identidade antes de operações sensíveis {#rf094}

- **Descrição:** Validar identidade antes de operações sensíveis no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Operação sensível só prossegue com verificação de identidade vinculada à solicitação; verificação ausente bloqueia.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “validar identidade antes de operações sensíveis”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091)

## RF095 — Verificar autorização do solicitante e agente {#rf095}

- **Descrição:** Verificar autorização do solicitante e agente no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Solicitante e identidade executora são avaliados separadamente; recusa de qualquer um impede a chamada externa.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “verificar autorização do solicitante e agente”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091), [RF093](#rf093)

## RF096 — Exigir aprovação para ações críticas {#rf096}

- **Descrição:** Exigir aprovação para ações críticas no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Uma ação marcada crítica só executa com aprovação administrativa válida, mesmo se o agente sugerir execução direta.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “exigir aprovação para ações críticas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF095](#rf095)

## RF097 — Registrar identidade do aprovador {#rf097}

- **Descrição:** Registrar identidade do aprovador no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Toda decisão contém identidade autenticada do aprovador, horário e pedido correspondente.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar identidade do aprovador”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091)

## RF098 — Aplicar segregação de funções {#rf098}

- **Descrição:** Aplicar segregação de funções no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Um solicitante impedido pela política de segregação não aprova a própria operação; aprovador elegível pode decidir.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “aplicar segregação de funções”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF093](#rf093)

## RF099 — Revogar credenciais e permissões {#rf099}

- **Descrição:** Revogar credenciais e permissões no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Uma credencial ou permissão revogada deixa de autorizar nova execução; tentativa posterior é auditada como negada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “revogar credenciais e permissões”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091)

## RF100 — Registrar eventos de autenticação {#rf100}

- **Descrição:** Registrar eventos de autenticação no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Login, falha de login e encerramento de sessão geram eventos sem senha ou token bruto.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar eventos de autenticação”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091)

## RF101 — Configurar políticas por organização, ambiente e recurso {#rf101}

- **Descrição:** Configurar políticas por organização, ambiente e recurso no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** Políticas distintas por organização, ambiente e recurso produzem decisões distintas no conjunto de teste.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar políticas por organização, ambiente e recurso”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](#rf091)

## RF102 — Impedir reutilização de autorizações fora do escopo {#rf102}

- **Descrição:** Impedir reutilização de autorizações fora do escopo no contexto de segurança, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Identidades e papéis de teste; política de autorização definida; integração de identidade simulada ou de laboratório.
- **Critérios de aceitação:** A autorização de uma operação não permite trocar solicitante, alvo ou parâmetros; reutilização fora do escopo é negada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “impedir reutilização de autorizações fora do escopo”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF095](#rf095), [RF097](#rf097)
