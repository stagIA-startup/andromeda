# Rede e topologia do laboratório

Topologia **proposta**. Endereços são exemplos de documentação e devem ser substituídos após verificar conflitos de rotas no host. Não representam uma rede existente.

## Topologia geral

```mermaid
flowchart TD
    H[Host de laboratório] --> V[Switch virtual isolado]
    V --> DC[VM Windows Server: AD DS e DNS]
    V --> WC[VM Windows cliente no domínio]
    V --> LC[VM Linux opcional]
    H --> D[Rede bridge Docker dedicada]
    D --> F[Next.js]
    D --> B[FastAPI e políticas]
    D --> A[Orquestrador e workers]
    D --> PG[(PostgreSQL)]
    D --> R[Redis]
    D --> G[GLPI externo e banco compatível]
    D --> M[E-mail sintético isolado]
    G -->|Coletor IMAPS| M
    D --> Z[Zabbix e banco compatível]
    D --> GW[Gateway com regras explícitas]
    GW -->|Somente destinos e portas permitidos| V
```

## Endereçamento ilustrativo

| Segmento ou recurso | Exemplo | Observação |
|---|---|---|
| Rede das VMs | `192.168.77.0/24` | Switch privado; sem bridge automática para a rede real |
| AD DS e DNS | `192.168.77.10` | DNS exclusivo do domínio de teste |
| Windows cliente | `192.168.77.20` | DNS aponta ao controlador do laboratório |
| Linux opcional | `192.168.77.30` | Acesso restrito por finalidade de teste |
| Bridge Docker | `172.28.77.0/24` | Sub-rede distinta, sujeita a conflito com VPNs e rotas locais |
| Domínio de teste | `ad.lab.test` | Nome ilustrativo exclusivo do laboratório |

O gateway deve implementar somente as rotas necessárias, sem encaminhar tráfego à rede real. Em instalações sem gateway controlável, manter os conectores e destinos no mesmo ambiente isolado de teste, sem expor o controlador de domínio ao host público.

## Comunicação Docker ↔ VMs

```mermaid
flowchart LR
    W[Worker no Docker] --> E[Executor e conector autorizado]
    E --> G[Gateway do laboratório]
    G -->|Consulta e operação delegada| AD[VM AD DS]
    Z[Zabbix] --> G
    G -->|Coleta permitida| C[VMs Windows e Linux]
    C -->|DNS interno| AD
    P[PostgreSQL e Redis] -.->|Sem porta publicada ao host| W
```

## Portas e protocolos candidatos

Liberar somente após escolher o protocolo do conector. A tabela é uma proposta de regras, não uma política já aplicada.

| Origem → destino | Porta/protocolo candidato | Finalidade e restrição |
|---|---|---|
| Cliente de domínio → DNS do laboratório | UDP/TCP 53 | Resolução interna; sem alteração de DNS da rede real |
| Cliente de domínio → AD | TCP/UDP 88 e demais portas necessárias ao domínio | Kerberos; validar também LDAP, SMB e RPC conforme a configuração Microsoft |
| Conector → AD | TCP 636, se LDAPS for escolhido | Consulta/alteração delegada com certificado válido |
| Executor → Windows Server | TCP 5986, se WinRM HTTPS for escolhido | Alternativa de administração; não abrir em conjunto sem necessidade |
| Zabbix → agente | TCP 10050, se coleta passiva | Somente do coletor autorizado |
| Agente → Zabbix | TCP 10051, se coleta ativa | TLS e identidade do agente conforme configuração |
| Navegador → painel/API/GLPI/Zabbix | HTTPS via entrada local controlada | Preferir publicação em loopback; sem exposição pública |
| Backend → PostgreSQL | TCP 5432 na rede Docker | Não publicar na interface externa |
| Backend/workers → Redis | TCP 6379 na rede Docker | Autenticação e segmentação; sem exposição externa |
| GLPI → servidor de e-mail de testes | TCP 3993 no exemplo GreenMail | IMAPS com certificado de laboratório confiável; não publicar na internet |
| Cliente sintético e GLPI → servidor de testes | TCP 3465 no exemplo GreenMail | SMTPS local para mensagem e notificação sintéticas |

A associação de clientes Windows ao domínio depende de um conjunto maior de serviços do AD, incluindo RPC dinâmico conforme configuração. Não tratar a linha Kerberos como lista exaustiva. O protocolo do conector de AD precisa ser definido antes de fechar o firewall.


A plataforma de IA não recebe acesso à caixa de suporte neste fluxo. Ver [configuração do e-mail de testes](email-testes.md).

## DNS e acesso

As VMs do domínio usam o DNS interno; containers resolvem nomes de serviços pela rede Docker e consultam o DNS do laboratório apenas quando necessário para nomes do domínio. Separar resolução de nomes de autorização: resolver um nome não permite executar uma operação.

Atualizações e chamadas a provedores externos de IA exigem saída controlada e política de dados aprovada. A conectividade de saída não deve criar rota de entrada pública. Acesso compartilhado futuro requer VPN privada, identidade e registro de acesso.

## Verificação planejada

Testar os caminhos permitidos e negados a partir de cada segmento, registrar rotas e regras sanitizadas e comprovar que VMs de laboratório não conseguem administrar recursos da rede real. Validar DNS, horário e certificado antes de testar autenticação ou execução.

## Referências para fechar a configuração

- [Microsoft: firewall para domínios Active Directory](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts).
- [Zabbix: coletas ativas e passivas](https://www.zabbix.com/documentation/current/en/manual/appendix/items/activepassive).

Validar os requisitos da versão efetivamente escolhida antes de provisionar regras.
