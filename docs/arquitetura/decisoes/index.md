# Decisões e pendências

Este registro distingue escolhas desta documentação de decisões ainda não aprovadas para o produto.

## Decisão arquitetural confirmada

[ADR-001 — Automação integrada a ITSM externos](001-integracao-itsm.md): o ITSM da empresa é a fonte oficial dos atendimentos; a plataforma mantém automação, aprovações e auditoria, com frontend próprio para acompanhar chamados em classificação/processamento e autorizar operações administrativas. Conectores e contratos continuam propostas sem implementação comprovada.

## Escolhas da entrega documental

- Usar MkDocs com Material, idioma pt-BR, navegação por módulos e geração local.
- Manter RF001–RF122, RNF001–RNF018 e RN001–RN010 como propostas. Prioridades e critérios são refinamentos sugeridos.
- Tratar arquitetura e MVP como propostas para uma implementação própria da startup, sem reutilização de código do TCC.
- Não publicar o site nem alterar visibilidade do repositório.

## Decisões a validar

| Tema | Questão para a equipe | Condição para fechar |
|---|---|---|
| Implementação própria | Quais componentes serão desenvolvidos primeiro pela startup? | Definir entregas e vincular evidências próprias aos RFs |
| MVP | Quais operações entram no MVP da startup? | Aprovar recorte e casos de teste |
| Segurança | Quais ações são críticas, quem aprova e por quanto tempo? | Matriz de papéis, recursos e política de expiração aprovada |
| Tecnologia | FastAPI, Next.js, PostgreSQL e Redis atendem ao recorte? Qual framework de agentes usar? | Comparação e ADR com contexto e consequências |
| Integrações | Quais versões/APIs de ITSM, modos de ingestão, mapeamentos de identidade/estado e limites? Como integrar Zabbix, Windows e rede? | Contrato e capacidades demonstrados por integração no laboratório |
| Operação | Quais SLO, volume, RTO, RPO e limites de custo? | Metas mensuráveis e teste representativo |
| Privacidade | Quais dados vão ao modelo e por quanto tempo ficam armazenados? | Revisão de finalidade, retenção e responsáveis |
| Produto | Qual cliente, plano e isolamento multiempresa? | Validação de problema e piloto autorizado |

## Registro futuro de decisões arquiteturais

Cada ADR deve registrar identificador, título, estado (proposta, aceita ou substituída), contexto, decisão, alternativas, consequências e vínculos para requisitos. Uma escolha só muda de estado após revisão identificada. A ADR-001 está aceita quanto ao limite do produto; escolhas técnicas pendentes exigem novos registros.

## Refinamentos operacionais propostos

Catálogo de autonomia, plano estruturado com falhas parciais, limites de conversa, regras determinísticas de monitoramento e perfis de rede foram detalhados como propostas. Não constituem novas ADRs aceitas nem promovem requisitos a implementados.

Validar responsáveis, operações por classe, limites por organização, critérios de recuperação, mecanismo de vínculo da aprovação ao plano e versões homologadas dos equipamentos. Registrar escolhas aprovadas em novas ADRs e reunir evidências próprias conforme a Definition of Done. Ver [origem e limites das referências](../../desenvolvimento/referencias-externas.md).
