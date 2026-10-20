# Active Directory e identidades

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF016 — Criar contas de usuários no Active Directory](#rf016) | Must | Proposto |
| [RF017 — Consultar usuários cadastrados](#rf017) | Must | Proposto |
| [RF018 — Atualizar informações cadastrais](#rf018) | Should | Proposto |
| [RF019 — Desativar contas de usuários](#rf019) | Should | Proposto |
| [RF020 — Reativar contas mediante autorização](#rf020) | Should | Proposto |
| [RF021 — Redefinir senhas mediante verificação de identidade](#rf021) | Should | Proposto |
| [RF022 — Adicionar usuários a grupos de segurança](#rf022) | Should | Proposto |
| [RF023 — Remover usuários de grupos de segurança](#rf023) | Should | Proposto |
| [RF024 — Consultar grupos e permissões atribuídos](#rf024) | Should | Proposto |
| [RF025 — Solicitar aprovação para concessão de acessos restritos](#rf025) | Must | Proposto |
| [RF026 — Gerenciar associações e configurações autorizadas de GPO](#rf026) | Could | Proposto |
| [RF027 — Identificar contas inativas ou inconsistentes](#rf027) | Could | Proposto |
| [RF028 — Registrar alterações realizadas no diretório](#rf028) | Must | Proposto |


## RF016 — Criar contas de usuários no Active Directory {#rf016}

- **Descrição:** Criar contas de usuários no Active Directory no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** A conta criada é encontrada por consulta independente ao AD com identificador e unidade organizacional esperados.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “criar contas de usuários no active directory”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF017](#rf017), [RF056](multiagentes.md#rf056), [RF060](multiagentes.md#rf060)

## RF017 — Consultar usuários cadastrados {#rf017}

- **Descrição:** Consultar usuários cadastrados no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** A consulta independente encontra o usuário de teste e informa inexistência para identificador desconhecido.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar usuários cadastrados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF018 — Atualizar informações cadastrais {#rf018}

- **Descrição:** Atualizar informações cadastrais no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** A leitura posterior no AD confirma apenas os atributos autorizados alterados; atributo protegido é recusado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “atualizar informações cadastrais”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF019 — Desativar contas de usuários {#rf019}

- **Descrição:** Desativar contas de usuários no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** A consulta independente ao AD confirma conta desabilitada; nova tentativa não gera alteração adicional.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “desativar contas de usuários”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF020 — Reativar contas mediante autorização {#rf020}

- **Descrição:** Reativar contas mediante autorização no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** A conta só passa a habilitada após autorização válida; autorização ausente preserva o estado desabilitado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “reativar contas mediante autorização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF021 — Redefinir senhas mediante verificação de identidade {#rf021}

- **Descrição:** Redefinir senhas mediante verificação de identidade no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** Após verificação de identidade válida, a redefinição é confirmada pelo diretório sem expor senha nos logs.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “redefinir senhas mediante verificação de identidade”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF022 — Adicionar usuários a grupos de segurança {#rf022}

- **Descrição:** Adicionar usuários a grupos de segurança no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** A consulta independente à associação de grupos confirma inclusão exclusivamente no grupo autorizado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “adicionar usuários a grupos de segurança”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF023 — Remover usuários de grupos de segurança {#rf023}

- **Descrição:** Remover usuários de grupos de segurança no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** A consulta independente confirma remoção do grupo alvo sem alterar outras associações.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “remover usuários de grupos de segurança”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF024 — Consultar grupos e permissões atribuídos {#rf024}

- **Descrição:** Consultar grupos e permissões atribuídos no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** O resultado lista grupos diretos e explicita limites de cálculo de permissões efetivas e grupos aninhados.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar grupos e permissões atribuídos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF025 — Solicitar aprovação para concessão de acessos restritos {#rf025}

- **Descrição:** Solicitar aprovação para concessão de acessos restritos no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** Pedido de grupo restrito cria aprovação pendente e não altera o AD antes de autorização válida.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “solicitar aprovação para concessão de acessos restritos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF057](multiagentes.md#rf057), [RF058](multiagentes.md#rf058)

## RF026 — Gerenciar associações e configurações autorizadas de GPO {#rf026}

- **Descrição:** Gerenciar associações e configurações autorizadas de GPO no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** Uma GPO de laboratório só é alterada no escopo autorizado; leitura independente confirma vínculo ou configuração solicitada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerenciar associações e configurações autorizadas de gpo”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF027 — Identificar contas inativas ou inconsistentes {#rf027}

- **Descrição:** Identificar contas inativas ou inconsistentes no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** Contas de teste fora do limiar configurado são listadas como suspeitas, sem desativação automática.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “identificar contas inativas ou inconsistentes”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF028 — Registrar alterações realizadas no diretório {#rf028}

- **Descrição:** Registrar alterações realizadas no diretório no contexto de active directory e identidades, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Domínio de laboratório isolado; conta técnica de privilégio mínimo; usuário e grupo de teste conhecidos.
- **Critérios de aceitação:** Cada alteração de diretório registra ator, alvo e resultado, sem incluir senha ou segredo.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar alterações realizadas no diretório”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)
