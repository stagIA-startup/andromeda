# Ambientes

Separação proposta; ainda não existem ambientes comprovados.

| Ambiente | Uso | Dados e integrações | Critério de passagem |
|---|---|---|---|
| Desenvolvimento | Implementar contratos e lógica | Dados sintéticos e conectores simulados | Testes de unidade e contrato |
| Laboratório | Validar efeitos reais e segurança | VMs e serviços isolados | Roteiros reproduzíveis e evidências |
| Homologação futura | Validar piloto autorizado | Integrações limitadas e dados aprovados | Revisão operacional, segurança e privacidade |
| Produção futura | Operação contratada | Apenas escopo comercial aprovado | SLO, recuperação e suporte definidos |

Credenciais, permissões, políticas, endpoints e persistência devem ser separados por ambiente. Uma aprovação emitida para laboratório não permite ação em produção.

Antes de qualquer piloto, definir responsáveis, monitoramento, recuperação, limite de custo e canal de intervenção humana. Publicação desta documentação permanece fora da entrega atual.
