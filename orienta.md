Eu gosto bastante da ideia! Principalmente porque vocês estão desenvolvendo uma arquitetura multiagente, na qual diferentes componentes especializados trabalham juntos. A analogia com o universo combina: cada galáxia representa um sistema independente, mas todos fazem parte de um ecossistema maior.
Eu criaria uma identidade chamada provisoriamente de Cosmos, com cada repositório recebendo o nome de uma galáxia.
[APOD: 8 września 2024 - M31: Galaktyka Andromedy](https://images.openai.com/static-rsc-4/4XvKc6vSyxzHXlnn5s0SKF1qFZf86e2VB8tFqspIoXzBa_Qp_ThoUPmX3ECPTA7Bdwxkbzo4fCRU206QlVmbPpNm_w6D7nxAHlVaNui34KVrsqPE3TcFuv-_rtIhmFCjCTRZfxOjbUq_M-wDYyq5w9juUHG4dP5zhhcYBBTs5_nmv7D4JSf0nxggiB6E0l_N?purpose=fullsize)
Andromeda — Documentação
andromeda
Uma das galáxias mais conhecidas. Seria a base de conhecimento e documentação de todo o projeto.
[Explore the Night Sky - NASA Science](https://images.openai.com/static-rsc-4/BWVlf1Mh_RyCJZkMAKv6eAY-b9fZH8AOt7rKMiGLYZC8IFiAxScmKcekaUP3Jm1dqj3ZSKLljp152I_FDqhWmy3erDwLarMg6uyQ40IqGb6qQXqM-5-yySkM70SyTfs8NiFZVmkcqu1TqwK3mxiwYfjK9CnH6cYtVxsnOf6YnV9rzGt1MiffWcqY8uJmz6Ya?purpose=fullsize)
Whirlpool — Backend
whirlpool
Uma galáxia espiral com uma estrutura marcante. Representaria os serviços e a lógica central da aplicação.
[NASA's Webb Rounds Out Picture of Sombrero Galaxy’s Disk - NASA Science](https://images.openai.com/static-rsc-4/wcUmiagQ_z0oiA6tK68ura3GfHmXd71hpUcyRre3iu-15Nc4JGzbmiSHp9_CME1T9TLuwtwg5DIBQ7AtfMxvLA2Pf9mprQmZRwyBhylmZB0gciu6v6_UH9MnC4bJch4q6kpsac6X439_DPQtO_-pk8GBhghDBYgXKfRu231IMNEPB41NK3zt9Ze2ivvlyPAF?purpose=fullsize)
Sombrero — Frontend
sombrero
Uma galáxia visualmente distinta, ideal para representar a interface e o painel administrativo.
[M33 - ADAM BLOCK - FINE ASTROPHOTOGRAPHY](https://images.openai.com/static-rsc-4/OGavWhKpOLHgiSZTkfMMgxcsu1nyujTyTBxYghJLYaidWaR2R5veevGsfI9F3gu5QN83Od_uXv6Pjt9OIB6hgbO6sCmMEpOEen3rxTPd5zGJA8rKZf1ld2JujEA5VApQSqt4YbyHXkK_oap9OruXz6b527B7iu48Bz3jWkHynszcSAw3v6ibcBZ5vvzzPmaZ?purpose=fullsize)
Triangulum — Orquestração de IA
triangulum
O nome remete à coordenação entre diferentes partes. Seria o serviço responsável por organizar os agentes especializados.
[A giant galaxy | ESO](https://images.openai.com/static-rsc-4/iD-awubJquJqncoqAnBzVp9pA2PEhZoBUMXf6ZTwOnlq80tCUOCHzxKrES0kxoJZboh1TFIckAc65Xy8W4Xfw7bsjl077cLjnOvqUa4xmvp7uAb6HoTqoEHphrVZ0zXuKxAiphyC4owq_vn5lHn_HHX4mvzX8I3lFTpe82Ag9lGW8IT44UogtJlYOwn9Wc-N?purpose=fullsize)
Centaurus A — Integrações
centaurus
Representaria a conexão com Active Directory, equipamentos de rede e sistemas externos.
[James Webb Space Telescope shows unusual Cartwheel Galaxy in a new light: Digital Photography Review](https://images.openai.com/static-rsc-4/1paBaPpTwqCBKaGqYcE14BvWYBb205__L0imyeO_eA3M8mj02kpFh0WT-YHuPXRy-7TUWHxWa78BaLMdjMlJV_w7RvxKvwn3jV4cgCHxezYd0wHXftEexjZM0g9G2jmjn40o_Y8PJ3L8QUxwWAoi3BXz9uq7TdqR7KZOilUe6rLRC71ALahzesjK7OVGHIGZ?purpose=fullsize)
Cartwheel — Monitoramento
cartwheel
Representaria a observabilidade da infraestrutura, o acompanhamento das execuções e os alertas.
cosmos / organização hipotética
andromeda
Documentação
whirlpool
Backend / API
sombrero
Frontend / Dashboard
triangulum
Orquestração multiagente
centaurus
Integrações
cartwheel
Monitoramento


Sim, é totalmente plausível e, para o projeto de vocês, eu considero uma das melhores decisões antes de avançar com os agentes de IA.
A ideia é construir um laboratório de infraestrutura corporativa local, onde vocês consigam simular o ambiente de TI de uma empresa e permitir que a IA execute tarefas reais, sem colocar uma infraestrutura de produção em risco.
Só faria uma mudança na proposta: não tentaria executar tudo em containers Docker. Alguns componentes funcionam muito bem em containers, mas o Windows Server com Active Directory é mais adequado a uma máquina virtual.
Painel administrativo + Portal de chamados
Frontend Next.js
Backend + Orquestrador de IA
FastAPI, agentes especializados e fila de tarefas
Agente AD
Agente de Chamados
Agente de Monitoramento
Laboratório de testes isolado
Windows Server
VM com Active Directory, DNS e GPO
GLPI
Container de chamados
Zabbix
Containers de monitoramento
Máquinas clientes
VMs Windows e Linux monitoradas
Arquitetura conceitual para desenvolvimento e testes locais.
Componente
Tecnologia sugerida
Execução
Active Directory
Windows Server 2022/2025
Máquina virtual
Computador corporativo
Windows 11
Máquina virtual
Sistema de chamados
GLPI
Docker
Monitoramento
Zabbix
Docker
Banco de dados
PostgreSQL e MySQL conforme serviço
Docker
Backend da plataforma
FastAPI
Docker
Painel administrativo
Next.js
Docker
Agentes de IA
Python + framework de agentes
Docker
Fila de tarefas
Redis
Docker
Windows Server em VM: vocês precisam testar criação de contas, grupos, permissões, políticas de grupo e integração com um domínio real. Um container Windows não substitui adequadamente um controlador de domínio com AD DS.
GLPI: permite simular chamados corporativos e integrar o agente de IA por API. Assim, vocês não precisam construir um sistema completo de chamados antes de testar a automação.
Zabbix: consegue monitorar máquinas Windows e Linux, gerar alertas e fornecer dados para que a IA interprete problemas de infraestrutura.
Máquinas clientes: são fundamentais para validar se as ações realmente produziram o resultado esperado, por exemplo, se uma política de grupo foi aplicada ou se um serviço voltou a funcionar.
O mais interessante é que esse laboratório permitiria realizar testes de ponta a ponta.
Cenário
Ação esperada da IA
Validação
Criar funcionário
Criar usuário no AD
Conta criada corretamente
Solicitar acesso
Pedir aprovação e adicionar ao grupo
Permissão aplicada após aprovação
Redefinir senha
Validar identidade e redefinir senha
Usuário consegue autenticar
Computador offline
Investigar alerta do Zabbix
Chamado aberto no GLPI
Problema de rede
Consultar equipamento e executar diagnóstico
Resultado registrado
Alteração de GPO
Solicitar aprovação e aplicar alteração
Política aplicada ao cliente
Chamado complexo
Delegar tarefas entre agentes
Execução coordenada e auditada
Por exemplo, vocês poderiam desligar propositalmente uma VM Windows, esperar o Zabbix detectar a indisponibilidade, criar um incidente no GLPI e verificar se o agente consegue diagnosticar o problema.
Isso permite avaliar não apenas se a IA responde corretamente, mas se ela realmente consegue operar um ambiente de TI.
Uma estimativa inicial para executar tudo na mesma máquina:
Ambiente
RAM aproximada
Windows Server com AD
4 GB
Windows cliente
4 GB
GLPI + banco
2–3 GB
Zabbix + banco
3–4 GB
Backend, agentes e painel
2–4 GB
Sistema operacional hospedeiro
3–5 GB
Esses valores são estimativas para planejamento, não requisitos mínimos oficiais.
- 16 GB RAM: possível com ambientes reduzidos e serviços executados por etapas.
- 32 GB RAM: minha recomendação para executar o laboratório completo com mais conforto.
- 64 GB RAM: interessante para múltiplas VMs e testes simultâneos.
Isso considera o uso de APIs externas de modelos de IA. Executar modelos grandes localmente pode exigir significativamente mais memória e GPU.
Seguindo a ideia dos nomes de galáxias, criaria um repositório privado específico para o laboratório, por exemplo, pinwheel-lab.
```arduino
pinwheel-lab/
├── README.md
├── docker/
│   ├── glpi/
│   │   └── compose.yml
│   ├── zabbix/
│   │   └── compose.yml
│   └── platform/
│       └── compose.yml
├── virtual-machines/
│   ├── windows-server/
│   ├── windows-client/
│   └── linux-client/
├── scripts/
│   ├── setup-ad.ps1
│   ├── create-test-users.ps1
│   └── generate-incidents.py
├── tests/
│   ├── active-directory/
│   ├── tickets/
│   └── monitoring/
└── docs/
    ├── architecture.md
    └── test-scenarios.md
```
Os arquivos de configuração, scripts de provisionamento e testes ficariam versionados. Já os discos das VMs, dados persistentes e credenciais não deveriam ser enviados ao GitHub.
Vocês podem usar Docker Compose para subir GLPI e Zabbix. Ambos possuem imagens e exemplos oficiais de implantação. 
[image](https://www.google.com/s2/favicons?domain=https://github.com&sz=32)
GitHub
+1

Para o Windows Server, usem um hipervisor como Hyper-V, Proxmox ou VirtualBox, observando as condições de virtualização do Active Directory. A Microsoft não oferece suporte ao AD DS como função de infraestrutura dentro de Windows containers. 
[image](https://www.google.com/s2/favicons?domain=https://github.com&sz=32)
GitHub
+1

O laboratório deve ficar em uma rede virtual isolada da rede doméstica ou corporativa real, especialmente porque os agentes poderão executar comandos administrativos. Usem um domínio fictício exclusivo para testes, contas sem privilégios excessivos e credenciais descartáveis.
Também recomendo criar um mecanismo de restauração do laboratório. Para o controlador de domínio, não utilizem simplesmente cópias de discos ou reversões arbitrárias de snapshots: sigam os procedimentos de backup e recuperação compatíveis com AD DS. 
[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com&sz=32)
Microsoft Learn

Por fim, se vocês trabalham em computadores diferentes, há duas possibilidades: cada um reproduzir o laboratório localmente com os mesmos scripts, ou manter um servidor de laboratório compartilhado, acessível por VPN privada.
Eu dividiria a implementação em três etapas:
1. Primeira entrega: Windows Server com AD, um cliente Windows e GLPI. Testar abertura de chamados, criação de usuários e aprovação de permissões.
2. Segunda entrega: adicionar Zabbix, monitoramento e geração automática de incidentes.
3. Terceira entrega: integrar os agentes de IA, o painel administrativo e os fluxos completos de autorização, execução e auditoria.
Assim vocês não precisam esperar toda a infraestrutura ficar pronta para começar a testar.
Minha principal pergunta agora é: em qual máquina vocês pretendem hospedar esse laboratório? Um computador Windows, um Linux ou um servidor dedicado? E quanto ele tem de RAM e processador?
Com isso consigo sugerir uma arquitetura de virtualização e containers que seja viável para o hardware de vocês.

