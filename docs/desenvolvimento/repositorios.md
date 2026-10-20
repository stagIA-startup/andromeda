# Arquitetura de Repositórios

Organização **proposta**; a existência e o estado dos outros repositórios não foram verificados. Nomes são identificadores internos e não nomes comerciais.

| Identificador | Responsabilidade | Situação conhecida |
|---|---|---|
| `andromeda` | Documentação técnica | Repositório atual |
| `whirlpool` | Backend e APIs | Destinação proposta |
| `sombrero` | Frontend e painel administrativo | Destinação proposta |
| `triangulum` | Orquestração multiagente | Destinação proposta |
| `centaurus` | Integrações | Futuro |
| `cartwheel` | Monitoramento | Futuro |
| `pinwheel-lab` | Infraestrutura e laboratório | Destinação proposta |

A startup desenvolverá código próprio, sem reutilizar código do TCC. Antes de documentar uma funcionalidade como implementada, registrar repositório, revisão do código, roteiro de reprodução e evidência associada ao requisito. A URL de `andromeda` foi confirmada pelo remoto Git local: [stagIA-startup/andromeda](https://github.com/stagIA-startup/andromeda). As demais URLs não foram confirmadas.

Contratos entre componentes devem ser versionados e revisados em conjunto. Mudanças de API, evento ou ferramenta precisam atualizar testes de contrato e documentação de integração.


## Responsabilidades e tecnologias propostas

| Repositório | Responsabilidades detalhadas | Stack prevista, sujeita a validação |
|---|---|---|
| `andromeda` | Requisitos, diagramas, decisões, planejamento e rastreabilidade | MkDocs Material, confirmado nesta entrega |
| `whirlpool` | APIs de automação, adaptadores ITSM, autenticação, regras de negócio e persistência das execuções | FastAPI, PostgreSQL e Redis |
| `sombrero` | Painel de supervisão de agentes, execuções, integrações, auditoria e aprovações | Next.js |
| `triangulum` | Orquestrador, agentes, planejamento, delegação e ferramentas autorizadas | Python; framework de agentes a definir |
| `centaurus` | Conectores de AD, GLPI, rede e APIs externas | Python; futuro, se a separação for necessária |
| `cartwheel` | Métricas, alertas e integração com Zabbix | Zabbix e stack de observabilidade a definir; futuro |
| `pinwheel-lab` | Compose, provisionamento, VMs, cenários e procedimentos de teste | Docker Compose, PowerShell e scripts de teste |

## Galáxias do ecossistema

As fotografias identificam os repositórios, sem representar estado de implementação. Tecnologias dos componentes da plataforma são propostas.

<div class="orbit-repositories" markdown="1">
<article class="orbit-repo" markdown="1">

![Mosaico do disco estelar da galáxia de Andrômeda, M31, observado pelo Hubble](../assets/images/andromeda.webp){ width="800" height="256" loading="lazy" decoding="async" }

<h3>andromeda</h3>
<p>Documentação</p>
<p class="orbit-meta">MkDocs · Material</p>
<p><span class="orbit-badge">Repositório atual</span></p>
<p class="orbit-meta"><a href="https://github.com/stagIA-startup/andromeda">GitHub ↗</a></p>
<p class="orbit-credit">NASA, ESA, J. Dalcanton (University of Washington, USA), B. F. Williams (University of Washington, USA), L. C. Johnson (University of Washington, USA), the PHAT team, and R. Gendler. <a href="https://esahubble.org/images/heic1502a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia espiral Whirlpool, M51, e sua companheira](../assets/images/whirlpool.webp){ width="800" height="555" loading="lazy" decoding="async" }

<h3>whirlpool</h3>
<p>Backend, APIs e regras de negócio</p>
<p class="orbit-meta">FastAPI · PostgreSQL · Redis</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">NASA, ESA, S. Beckwith (STScI), and The Hubble Heritage Team (STScI/AURA) <a href="https://esahubble.org/images/heic0506a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia Sombrero, M104, com núcleo luminoso e faixa escura de poeira](../assets/images/sombrero.webp){ width="800" height="448" loading="lazy" decoding="async" }

<h3>sombrero</h3>
<p>Frontend e painel de supervisão da automação</p>
<p class="orbit-meta">Next.js</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">NASA/ESA and The Hubble Heritage Team (STScI/AURA) <a href="https://esahubble.org/images/opo0328a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia espiral Triangulum, M33, observada pelo Hubble](../assets/images/triangulum.webp){ width="800" height="450" loading="lazy" decoding="async" }

<h3>triangulum</h3>
<p>Orquestração e agentes especializados</p>
<p class="orbit-meta">Python · framework a validar</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">NASA, ESA, and M. Durbin, J. Dalcanton, and B. F. Williams (University of Washington) <a href="https://esahubble.org/images/heic1901a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia Centaurus A, NGC 5128, e seu halo estelar](../assets/images/centaurus.webp){ width="800" height="415" loading="lazy" decoding="async" }

<h3>centaurus</h3>
<p>Conectores corporativos</p>
<p class="orbit-meta">Python · APIs de integração</p>
<p><span class="orbit-badge">Futuro</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">Image credit: ESA/Hubble, NASA, Digitized Sky Survey, MPG/ESO Acknowledgement: Davide de Martin <a href="https://esahubble.org/images/heic1415a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia Cartwheel com sua estrutura em anel](../assets/images/cartwheel.webp){ width="731" height="560" loading="lazy" decoding="async" }

<h3>cartwheel</h3>
<p>Monitoramento e observabilidade</p>
<p class="orbit-meta">Zabbix · stack a validar</p>
<p><span class="orbit-badge">Futuro</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">ESA/Hubble &amp; NASA <a href="https://esahubble.org/images/potw1036a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia espiral Pinwheel, M101, observada pelo Hubble](../assets/images/pinwheel-lab.webp){ width="716" height="560" loading="lazy" decoding="async" }

<h3>pinwheel-lab</h3>
<p>Infraestrutura corporativa local</p>
<p class="orbit-meta">Docker Compose · VMs</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">Image: European Space Agency &amp; NASA Acknowledgements: Project Investigators for the original Hubble data: K.D. Kuntz (GSFC), F. Bresolin (University of Hawaii), J. Trauger (JPL), J. Mould (NOAO), and Y.-H. Chu (University of Illinois, Urbana) Image processing: Davide De Martin (ESA/Hubble) CFHT image: Canada-France-Hawaii Telescope/J.-C. Cuillandre/Coelum NOAO image: George Jacoby, Bruce Bohannan, Mark Hanna/NOAO/AURA/NSF <a href="https://esahubble.org/images/heic0602a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
</div>


## Organização no GitHub

```mermaid
flowchart TD
    G[Ecossistema no GitHub] --> A[andromeda: documentação atual]
    G --> W[whirlpool: backend planejado]
    G --> S[sombrero: frontend planejado]
    G --> T[triangulum: agentes planejados]
    G -.-> C[centaurus: separação futura]
    G -.-> R[cartwheel: separação futura]
    G --> P[pinwheel-lab: laboratório planejado]
```

O diagrama organiza responsabilidades, sem afirmar que todos os repositórios já foram criados. A organização GitHub do projeto além do remoto atual ainda precisa ser confirmada.

## Dependências entre componentes

```mermaid
flowchart LR
    S[sombrero] -->|Contrato HTTP| W[whirlpool]
    W -->|Tarefas persistidas| T[triangulum]
    T -->|Chamadas autorizadas| C[Conectores; futuro centaurus]
    C --> E[Sistemas corporativos]
    R[Observabilidade; futuro cartwheel] -.-> W
    R -.-> T
    P[pinwheel-lab] -.->|Provisiona ambiente de teste| E
    A[andromeda] -.->|Documenta contratos e requisitos| W
    A -.-> T
```

## Comunicação entre frontend, backend e agentes

```mermaid
sequenceDiagram
    participant S as sombrero
    participant W as whirlpool
    participant Q as Redis e workers
    participant T as triangulum
    participant I as ITSM externo e conector
    I->>W: Entregar evento normalizado e autenticado
    W->>W: Persistir vínculo externo e estado de execução
    W->>Q: Agendar tarefa deduplicada
    W-->>S: Exibir estado da automação ao administrador
    Q->>T: Entregar tarefa autorizada
    T->>W: Consultar política e solicitar aprovação se exigida
    W-->>S: Exibir pedido ao administrador
    S->>W: Registrar decisão autenticada
    W->>Q: Sinalizar retomada após revalidação
    T->>W: Registrar resultado verificado
    W->>I: Publicar no chamado externo e confirmar
    S->>W: Consultar andamento da automação
    W-->>S: Execução, auditoria e link ao ITSM
```

## Integrações com a infraestrutura corporativa

```mermaid
flowchart LR
    T[Agentes especializados] --> P[Motor de políticas]
    P --> E[Executores autorizados]
    E --> C[Camada de conectores]
    C --> AD[Active Directory em VM]
    C --> G[GLPI]
    C --> N[Equipamentos de rede]
    Z[Zabbix] -->|Eventos autenticados| C
    C --> B[Backend de automação e vínculos ITSM]
    E --> A[Auditoria]
```

## Fronteiras para evitar sobreposição

`whirlpool` é a fonte proposta das regras de negócio, das decisões administrativas e do estado da aplicação. `triangulum` interpreta e coordena, sem implementar uma segunda fonte de permissões. `sombrero` apresenta o estado de automação e coleta decisões administrativas; o backend valida toda ação. O ITSM externo mantém o atendimento oficial, seu portal, SLA e notificações. Os adaptadores começam em `whirlpool` ou em sua camada de integração, com contrato comum; futura extração para `centaurus` preserva o contrato.

Conectores começam como módulos internos com contratos definidos. A extração para `centaurus` e `cartwheel` depende de necessidade real de manutenção e implantação, preservando autorização e auditoria centralizadas. `pinwheel-lab` mantém infraestrutura e dados sintéticos, sem receber discos de VMs, bancos persistentes ou credenciais no Git.

## Contratos e evolução

Versionar APIs, eventos, ferramentas e requisitos correspondentes. Uma mudança incompatível precisa de revisão entre os componentes afetados e teste de contrato. Publicação, implantação e estratégia de versões ainda não foram definidas.

[Fontes e condições de uso das fotografias](creditos.md).
