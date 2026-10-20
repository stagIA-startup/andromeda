# Roadmap proposto

Não há datas ou compromissos de entrega aprovados.

| Etapa | Resultado esperado | Critério de saída |
|---|---|---|
| 1. Revisão do backlog ITSM | ADR-001 registrada, RF001–RF015 revisados, prioridades e políticas validadas | Equipe aprova critérios e mapeamentos de identidade/estado |
| 2. Contrato e conector candidato | Contrato comum ITSM, fixtures de dois fornecedores e plano do conector GLPI | Agente independente de payload proprietário; código próprio, sem reutilização do TCC |
| 3. Laboratório isolado | AD em VM, cliente, GLPI externo, e-mail sintético e Zabbix preparados | Coleta pelo GLPI, API, identidade, TLS e restauração validados |
| 4. Fluxo vertical candidato | E-mail → GLPI → conector → agentes → política/aprovação → efeito → GLPI | Resposta externa confirmada, deduplicação, recuperação de API e negativos de segurança demonstrados |
| 5. Validação do produto | Resultados com linha de base e limitações | Critérios revisados pela equipe e dados reproduzíveis |
| 6. Evolução de produto | Novos adaptadores ITSM, hipóteses B2B e piloto limitado | Cada fornecedor validado por contrato, integração e controles operacionais |

GPO, remediação de rede, agentes cooperativos e SaaS multiempresa só entram após novo recorte e revisão de riscos. A passagem de etapa não promove automaticamente todos os RFs a concluídos: aplicar a [Definition of Done](definition-of-done.md).

## Evolução das integrações

GLPI é o ITSM externo do primeiro laboratório proposto; começar com consulta periódica e validar webhook conforme capacidades da instalação. Zammad, Jira Service Management, ServiceNow e outros fornecedores entram somente após análise de API, identidade, limites, estados e segurança. Não há prazo ou suporte pronto presumido.

O limite de produto confirmado na [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md) vale para todas as etapas: não construir um portal ITSM completo nem transferir o atendimento oficial para a plataforma. Integração direta de e-mail é estudo futuro opcional, fora do fluxo principal.
