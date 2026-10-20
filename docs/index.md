---
hide:
  - navigation
  - toc
---

<div class="orbit-hero" markdown>
<div markdown>
<p class="orbit-eyebrow">Conhecimento conectado · Andromeda</p>

# Andromeda

<p class="orbit-lead">Documentação técnica de uma plataforma de automação inteligente de TI integrada a sistemas ITSM e baseada em sistemas multiagentes.</p>

Do chamado à execução autorizada: requisitos, decisões e integrações para construir a plataforma da startup.

<div class="orbit-actions" markdown>

[Explorar o projeto](visao-geral/index.md){ .md-button .md-button--primary }
[Ver a arquitetura](arquitetura/index.md){ .md-button }

</div>
</div>
<figure>
<img src="assets/images/andromeda-hero.webp" alt="Mosaico de observações do Hubble mostrando o disco estelar da galáxia de Andrômeda, M31" width="1200" height="383" fetchpriority="high" decoding="async">
<figcaption class="orbit-credit">NASA, ESA, J. Dalcanton (University of Washington, USA), B. F. Williams (University of Washington, USA), L. C. Johnson (University of Washington, USA), the PHAT team, and R. Gendler. <a href="https://esahubble.org/images/heic1502a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</figcaption>
</figure>
</div>

<div class="orbit-stats"><span><strong>122</strong> requisitos funcionais</span><span><strong>9</strong> módulos de requisitos</span><span><strong>7</strong> responsabilidades no ecossistema</span></div>

<!-- A ideia surgiu de um TCC. A startup desenvolverá código próprio, sem
reutilizar código do trabalho acadêmico. Não promover requisitos a implementados
sem evidências reproduzíveis. Alertas editoriais ficam apenas neste comentário. -->

## Explore a documentação

<div class="grid cards" markdown>

- :material-compass-outline: **[Visão geral](visao-geral/index.md)**

    Objetivos, escopo e pessoas envolvidas na construção do produto.

- :material-format-list-checks: **[Engenharia de Requisitos](requisitos/index.md)**

    Backlog por módulo, critérios de aceitação e rastreabilidade.

- :material-graph-outline: **[Arquitetura](arquitetura/index.md)**

    Agentes, serviços, políticas e comunicação entre componentes.

- :material-server-network: **[Infraestrutura e Laboratório](infraestrutura/index.md)**

    VMs, containers e cenários controlados de integração.

- :material-code-braces: **[Desenvolvimento](desenvolvimento/index.md)**

    Execução local, tecnologias e estratégia de testes.

</div>

## Uma plataforma, responsabilidades especializadas

| Capacidade proposta | Papel na operação |
|---|---|
| Automação integrada a ITSM | Receber, classificar e responder no sistema de atendimento já usado pela empresa |
| Arquitetura multiagente | Encaminhar tarefas a agentes com capacidades específicas |
| Supervisão administrativa | Aprovar operações restritas e assumir exceções |
| Integrações corporativas | Adaptadores ITSM propostos para GLPI, Zammad, Jira Service Management, ServiceNow e outros; ferramentas para AD, rede e Zabbix |
| Laboratório de testes | Verificar efeitos em um ambiente local isolado |

O objetivo é automatizar atividades operacionais de TI com autorização, verificação e auditoria. O ITSM externo é a fonte oficial dos chamados; o funcionário abre e acompanha o atendimento nessa ferramenta ou por e-mail coletado por ela. O painel próprio supervisiona agentes e aprovações, sem substituir um ITSM. Consulte a [decisão arquitetural](arquitetura/decisoes/001-integracao-itsm.md). A startup terá implementação própria; o TCC foi a origem da ideia, sem reutilização de seu código. Os requisitos e a arquitetura apresentados são propostas para validação da equipe.

## Ecossistema de repositórios

Cada galáxia representa uma responsabilidade. Apenas `andromeda` está confirmado neste repositório; os demais são planejados, e `centaurus` e `cartwheel` dependem da necessidade de separação.

<div class="orbit-repositories" markdown="1">
<article class="orbit-repo" markdown="1">

![Mosaico do disco estelar da galáxia de Andrômeda, M31, observado pelo Hubble](assets/images/andromeda.webp){ width="800" height="256" loading="lazy" decoding="async" }

<h3>andromeda</h3>
<p>Documentação</p>
<p class="orbit-meta">MkDocs · Material</p>
<p><span class="orbit-badge">Repositório atual</span></p>
<p class="orbit-meta"><a href="https://github.com/stagIA-startup/andromeda">GitHub ↗</a></p>
<p class="orbit-credit">NASA, ESA, J. Dalcanton (University of Washington, USA), B. F. Williams (University of Washington, USA), L. C. Johnson (University of Washington, USA), the PHAT team, and R. Gendler. <a href="https://esahubble.org/images/heic1502a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia espiral Whirlpool, M51, e sua companheira](assets/images/whirlpool.webp){ width="800" height="555" loading="lazy" decoding="async" }

<h3>whirlpool</h3>
<p>Backend, APIs e regras de negócio</p>
<p class="orbit-meta">FastAPI · PostgreSQL · Redis</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">NASA, ESA, S. Beckwith (STScI), and The Hubble Heritage Team (STScI/AURA) <a href="https://esahubble.org/images/heic0506a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia Sombrero, M104, com núcleo luminoso e faixa escura de poeira](assets/images/sombrero.webp){ width="800" height="448" loading="lazy" decoding="async" }

<h3>sombrero</h3>
<p>Frontend e painel de supervisão da automação</p>
<p class="orbit-meta">Next.js</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">NASA/ESA and The Hubble Heritage Team (STScI/AURA) <a href="https://esahubble.org/images/opo0328a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia espiral Triangulum, M33, observada pelo Hubble](assets/images/triangulum.webp){ width="800" height="450" loading="lazy" decoding="async" }

<h3>triangulum</h3>
<p>Orquestração e agentes especializados</p>
<p class="orbit-meta">Python · framework a validar</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">NASA, ESA, and M. Durbin, J. Dalcanton, and B. F. Williams (University of Washington) <a href="https://esahubble.org/images/heic1901a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia Centaurus A, NGC 5128, e seu halo estelar](assets/images/centaurus.webp){ width="800" height="415" loading="lazy" decoding="async" }

<h3>centaurus</h3>
<p>Conectores corporativos</p>
<p class="orbit-meta">Python · APIs de integração</p>
<p><span class="orbit-badge">Futuro</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">Image credit: ESA/Hubble, NASA, Digitized Sky Survey, MPG/ESO Acknowledgement: Davide de Martin <a href="https://esahubble.org/images/heic1415a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia Cartwheel com sua estrutura em anel](assets/images/cartwheel.webp){ width="731" height="560" loading="lazy" decoding="async" }

<h3>cartwheel</h3>
<p>Monitoramento e observabilidade</p>
<p class="orbit-meta">Zabbix · stack a validar</p>
<p><span class="orbit-badge">Futuro</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">ESA/Hubble &amp; NASA <a href="https://esahubble.org/images/potw1036a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
<article class="orbit-repo" markdown="1">

![Galáxia espiral Pinwheel, M101, observada pelo Hubble](assets/images/pinwheel-lab.webp){ width="716" height="560" loading="lazy" decoding="async" }

<h3>pinwheel-lab</h3>
<p>Infraestrutura corporativa local</p>
<p class="orbit-meta">Docker Compose · VMs</p>
<p><span class="orbit-badge">Planejado</span></p>
<p class="orbit-meta">URL ainda não confirmada</p>
<p class="orbit-credit">Image: European Space Agency &amp; NASA Acknowledgements: Project Investigators for the original Hubble data: K.D. Kuntz (GSFC), F. Bresolin (University of Hawaii), J. Trauger (JPL), J. Mould (NOAO), and Y.-H. Chu (University of Illinois, Urbana) Image processing: Davide De Martin (ESA/Hubble) CFHT image: Canada-France-Hawaii Telescope/J.-C. Cuillandre/Coelum NOAO image: George Jacoby, Bruce Bohannan, Mark Hanna/NOAO/AURA/NSF <a href="https://esahubble.org/images/heic0602a/">Fonte original</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</article>
</div>


[Entenda a arquitetura dos repositórios →](desenvolvimento/repositorios.md)

## Como ler este portal

Os identificadores dos requisitos são estáveis. Prioridades e critérios são sugestões para revisão; evidências listadas são esperadas e não resultados de testes já realizados. Consulte as [decisões pendentes](arquitetura/decisoes/index.md) e a [Definition of Done](desenvolvimento/definition-of-done.md).

As fotografias foram redimensionadas e convertidas para WebP, com créditos completos junto de cada uso. Consulte as [fontes e condições de uso](desenvolvimento/creditos.md).
