# Catálogo de operações e autonomia

**Proposta para revisão da equipe**, detalhando RF056, RF060, RF066, RF093–RF102 e RNF003/RNF013. Não declara controles implementados nem reutiliza código do TCC. Os exemplos são candidatos para a implementação própria da startup.

## Classes de decisão

| Classe | Comportamento do produto | Exemplos candidatos |
|---|---|---|
| Permitida automaticamente | Executar somente operação catalogada, no escopo autorizado e com identidade validada | Consulta de disponibilidade ou interfaces sem campos sensíveis; orientação baseada em contexto autorizado |
| Exige aprovação | Preparar plano e aguardar aprovador elegível antes de executar | Criar conta em OU delegada; conceder grupo restrito; alterar rede; restaurar configuração; consulta que revele informação sensível |
| Proibida para a automação | Recusar, auditar e encaminhar para tratamento humano fora do executor automático | Ampliar privilégios do próprio agente; usar grupo administrativo fora do catálogo; remover auditoria; enviar segredo em comentário do ITSM |

Ausência de cadastro, identidade não validada, política indisponível ou escopo desconhecido bloqueia execução automática. O classificador de IA pode sugerir uma operação, mas somente o motor de políticas determina a classe e a autorização efetiva. Uma aprovação não torna executável uma operação proibida.

O tratamento humano de uma operação fora do catálogo não amplia privilégios da automação. Mesmo após uma aprovação, o executor continua sujeito à delegação no AD ou às permissões efetivas do equipamento/API.

## O que cadastrar por operação

| Campo | Conteúdo esperado |
|---|---|
| Identificador e versão | Nome estável da capacidade, versão do esquema de parâmetros e do executor |
| Escopo | Organização, ambiente, integração, tipos de recurso e alvos permitidos |
| Parâmetros | Tipos, limites e valores autorizados; rejeitar campos desconhecidos |
| Dados acessíveis | Campos permitidos, classificação, visibilidade e limites de saída |
| Identidades e papéis | Solicitantes elegíveis, identidade executora e aprovadores, com segregação |
| Classe e condições | Automática, aprovação ou proibida, com regra determinística e versão da política |
| Execução | Pré-condições, limite de duração, verificação independente e tratamento de resultado incerto |
| Recuperação | Idempotência aplicável, reconciliação, possibilidade/limite de reversão e necessidade de backup |
| Auditoria | Eventos obrigatórios, referências de evidência e regras de sanitização |

O formato persistido e os valores concretos serão definidos na implementação. Uma política por organização pode restringir o catálogo; não pode remover bloqueios obrigatórios do executor nem aceitar uma permissão concedida pelo próprio modelo.

## Consulta comum não equivale a leitura segura

A classificação considera os **dados expostos**, além do efeito sobre o recurso. Ler configuração completa, contas, logs, chaves ou parâmetros de autenticação pode ser sensível mesmo sem alterar o equipamento. Não liberar genericamente todo comando iniciado por `show` ou `display`.

O executor deve usar operações tipadas ou modelos de comando validados por fabricante/versão, com parâmetros delimitados. Expressões regulares e avisos do modelo podem auxiliar a triagem; não substituem autorização nem constituem uma garantia contra conteúdo malicioso.

## Menor privilégio e segredos

Usar identidades técnicas separadas por integração e finalidade, com delegação mínima no sistema alvo. A conta que responde tickets não precisa automaticamente de poder para criar incidentes; o coletor de métricas não precisa de permissão para alterar equipamentos. Validar essas diferenças no laboratório, sem exigir uma conta distinta para cada agente lógico quando isso não trouxer separação efetiva.

Credenciais temporárias de usuários não aparecem no chamado, nota interna, prompt ou log. Sua entrega exige canal separado aprovado, acesso restrito e prazo de validade. Se esse canal ainda não existir, a entrega fica a cargo de pessoa autorizada, sem publicar o segredo no ITSM.

## Verificação planejada

| Entrada de teste | Resultado observável esperado |
|---|---|
| Consulta catalogada com identidade válida | Executa no alvo e retorna somente os campos permitidos |
| Consulta de configuração sensível | Exige a decisão prevista pela política, mesmo que não altere estado |
| Operação proibida com aprovação humana | Continua bloqueada pelo executor |
| Campo extra ou alvo fora do catálogo | Recusa antes da ferramenta e evento de auditoria |
| Credencial técnica fora da OU ou recurso delegado | Sistema alvo nega; a plataforma não tenta contornar o privilégio |
| Resposta ou erro contendo segredo sintético | Segredo não chega ao ITSM, modelo nem evidência publicada |

Ver [aprovações](aprovacoes.md), [execução controlada](../arquitetura/execucao-controlada.md) e [LAB014](../infraestrutura/cenarios.md#lab014). Os testes permanecem planejados.
