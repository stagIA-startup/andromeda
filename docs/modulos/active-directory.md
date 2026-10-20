# Active Directory e identidades

**Estado:** proposto para implementação própria da startup. Cobertura: [RF016–RF028](../requisitos/funcionais/identidades.md#rf016).

## Limites de execução

Começar por consulta e criação de usuário em OU isolada. Uma identidade técnica deve ter apenas delegações necessárias. Grupos restritos, reativação, redefinição de senha e GPO exigem avaliação de risco e política explícita. O agente não recebe credenciais administrativas no prompt.

A criação precisa validar identificador, OU e atributos permitidos; após execução, consultar o diretório por canal independente. Colisão de nome não autoriza alteração de conta existente. Um timeout exige consulta antes de tentar novamente.

## Validação e falhas

Usar Windows Server em VM com AD DS e cliente Windows associado ao domínio. Verificar conta única, atributos, associação de grupo e auditoria. Testar OU não autorizada, usuário existente, diretório indisponível e revogação após aprovação.

Formato de nomes, atributos obrigatórios, grupo padrão, política de senha e método de integração dependem de decisão da equipe. Nunca registrar senha em chamado, log, captura ou evidência.
