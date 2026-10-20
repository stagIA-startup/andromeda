# Equipamentos de rede

**Estado:** proposto para implementação própria da startup. Cobertura: [RF029–RF040](../requisitos/funcionais/rede.md#rf029).

## Operação proposta

Manter inventário, consultar interfaces e conectividade e executar diagnósticos de uma lista permitida. Protocolos, fabricantes e comandos precisam ser definidos por conector; não há suporte universal declarado.

Mudanças de configuração, restaurações e operações disruptivas exigem autorização vinculada ao dispositivo e parâmetros. Antes de alterar, preservar configuração quando suportado, definir verificação e estratégia de reversão. Se o dispositivo não permite reversão confiável, declarar a limitação antes de aprovar.

## Validação

Executar apenas em dispositivo de laboratório ou simulador compatível. Testar indisponibilidade, comando proibido, falha após mudança e restauração. Confirmar estado por nova consulta, com saída sanitizada. Falha de reversão exige intervenção humana e não deve ser descrita como recuperação bem-sucedida.

## Perfis e procedimentos

Os [perfis de execução por plataforma](../infraestrutura/perfis-rede.md) detalham inventário, identidade SSH/certificado, simulação, backup como pré-condição e verificação independente. Fabricante/versão sem perfil homologado não permite comando arbitrário por um executor genérico. Consulta sensível usa o [catálogo de autonomia](../seguranca/catalogo-operacoes.md), mesmo sem alterar o dispositivo.
