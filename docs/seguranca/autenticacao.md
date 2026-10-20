# Autenticação

**Proposta:** identificar usuários, técnicos, administradores e serviços antes de conceder acesso. Requisitos relacionados: [RF091–RF092](../requisitos/funcionais/seguranca.md#rf091), [RF094](../requisitos/funcionais/seguranca.md#rf094) e [RF100](../requisitos/funcionais/seguranca.md#rf100).

Provedor corporativo, protocolo, duração de sessão e exigência de fatores adicionais ainda serão definidos. Não presumir que a integração com AD para operações administrativas já fornece autenticação da plataforma.

## Controles esperados

Validar a origem e validade da identidade, expirar sessões e recusar credenciais inválidas. Operações sensíveis exigem verificação de identidade vinculada à solicitação. Contas técnicas devem ser distintas das pessoas e dos agentes lógicos; segredos ficam sob gestão do executor.

## Identidade do solicitante externo

A credencial do conector autentica o acesso técnico ao ITSM, não prova por si só quem solicitou a ação. Resolver o solicitante pelo ID retornado pela API autorizada e validar sua associação à identidade corporativa antes de operações sensíveis. Nome, endereço From e Reply-To no conteúdo não concedem permissão; divergência ou ambiguidade exige verificação adicional.

## Verificação planejada

Testar login válido e inválido, sessão expirada, emissor não confiável, credencial revogada e tentativa de acesso administrativo com papel comum. Registrar evento sanitizado com correlação; não registrar senha nem token bruto.
