# Equipamentos de rede

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF029 — Cadastrar equipamentos de rede](#rf029) | Should | Proposto |
| [RF030 — Consultar informações e configurações](#rf030) | Should | Proposto |
| [RF031 — Verificar estado operacional dos equipamentos](#rf031) | Should | Proposto |
| [RF032 — Executar comandos de diagnóstico](#rf032) | Should | Proposto |
| [RF033 — Alterar configurações mediante autorização](#rf033) | Should | Proposto |
| [RF034 — Criar backups de configurações](#rf034) | Should | Proposto |
| [RF035 — Restaurar configurações mediante autorização](#rf035) | Should | Proposto |
| [RF036 — Identificar dispositivos com falhas de comunicação](#rf036) | Should | Proposto |
| [RF037 — Consultar interfaces, IPs e conectividade](#rf037) | Should | Proposto |
| [RF038 — Registrar comandos executados e resultados](#rf038) | Should | Proposto |
| [RF039 — Solicitar aprovação para operações potencialmente disruptivas](#rf039) | Should | Proposto |
| [RF040 — Validar alterações e realizar reversão quando possível](#rf040) | Should | Proposto |


## RF029 — Cadastrar equipamentos de rede {#rf029}

- **Descrição:** Cadastrar equipamentos de rede no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** O equipamento cadastrado recebe identificador e referência de integração; endereço duplicado segue a política de unicidade.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “cadastrar equipamentos de rede”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF030 — Consultar informações e configurações {#rf030}

- **Descrição:** Consultar informações e configurações no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** A consulta retorna configuração permitida e origem temporal; segredos presentes na saída são mascarados.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar informações e configurações”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF031 — Verificar estado operacional dos equipamentos {#rf031}

- **Descrição:** Verificar estado operacional dos equipamentos no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** Um dispositivo acessível retorna estado observado; dispositivo inacessível é marcado indisponível ou desconhecido, sem sucesso fictício.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “verificar estado operacional dos equipamentos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF032 — Executar comandos de diagnóstico {#rf032}

- **Descrição:** Executar comandos de diagnóstico no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** Somente diagnóstico da lista permitida é executado; comando fora da lista é bloqueado e auditado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “executar comandos de diagnóstico”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF033 — Alterar configurações mediante autorização {#rf033}

- **Descrição:** Alterar configurações mediante autorização no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** A leitura posterior no equipamento confirma mudança autorizada; ausência de autorização mantém configuração anterior.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “alterar configurações mediante autorização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF034 — Criar backups de configurações {#rf034}

- **Descrição:** Criar backups de configurações no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** O backup pode ser recuperado e comparado à configuração de origem, com acesso restrito e versão identificada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “criar backups de configurações”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF035 — Restaurar configurações mediante autorização {#rf035}

- **Descrição:** Restaurar configurações mediante autorização no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** A restauração autorizada em equipamento de laboratório recupera a configuração alvo e registra resultado da verificação.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “restaurar configurações mediante autorização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF036 — Identificar dispositivos com falhas de comunicação {#rf036}

- **Descrição:** Identificar dispositivos com falhas de comunicação no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** Falha de comunicação simulada gera identificação do dispositivo e instante da última observação válida.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “identificar dispositivos com falhas de comunicação”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF037 — Consultar interfaces, IPs e conectividade {#rf037}

- **Descrição:** Consultar interfaces, IPs e conectividade no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** O diagnóstico informa interfaces, endereços e resultado de conectividade do dispositivo de teste sem revelar segredos.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar interfaces, ips e conectividade”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF038 — Registrar comandos executados e resultados {#rf038}

- **Descrição:** Registrar comandos executados e resultados no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** Cada comando registra execução, equipamento, saída sanitizada e código ou estado de resultado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar comandos executados e resultados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF039 — Solicitar aprovação para operações potencialmente disruptivas {#rf039}

- **Descrição:** Solicitar aprovação para operações potencialmente disruptivas no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** Uma operação disruptiva permanece pendente e não chega ao equipamento até aprovação válida.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “solicitar aprovação para operações potencialmente disruptivas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF040 — Validar alterações e realizar reversão quando possível {#rf040}

- **Descrição:** Validar alterações e realizar reversão quando possível no contexto de equipamentos de rede, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Equipamento de laboratório cadastrado; integração autorizada; configuração anterior preservada quando aplicável.
- **Critérios de aceitação:** Uma validação negativa aciona reversão quando suportada; falha de reversão interrompe o fluxo e aciona técnico.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “validar alterações e realizar reversão quando possível”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Registro da execução e comparação do estado antes/depois no sistema alvo, com dados sanitizados.
- **Dependências propostas:** [RF034](#rf034), [RF035](#rf035), [RF061](multiagentes.md#rf061)
