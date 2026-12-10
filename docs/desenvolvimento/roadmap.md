# Roadmap proposto

Dez etapas em quatro fases, da revisão do backlog até 20 empresas. Cada etapa só termina quando o critério de saída é demonstrado. **Não há datas ou compromissos de entrega aprovados.**

```mermaid
flowchart LR
    A[Fundação<br/>etapas 1 a 3] --> B[MVP<br/>etapas 4 e 5]
    B --> C[Operação na VPS<br/>etapas 6 a 8]
    C --> D[Mercado<br/>etapas 9 e 10]
```

## Fase 1: Fundação

| Etapa | Resultado esperado | Critério de saída |
|---|---|---|
| 1. Backlog e decisões | RF001–RF015, prioridades e políticas revisados; modelo de IA e hospedagem registrados em ADR | Equipe aprova o recorte do [MVP](../produto/mvp.md), os mapeamentos de identidade e estado e os dados que podem ir ao modelo |
| 2. Contrato e conector | Contrato comum ITSM, dados de teste de dois fornecedores e plano do conector da ferramenta de help desk | Agente não depende do formato de um fornecedor; código próprio, sem reutilização do TCC |
| 3. Laboratório isolado | AD em VM, cliente Windows, ferramenta de help desk, e-mail sintético e Zabbix | Coleta pela ferramenta de help desk, API, identidade, TLS e restauração validados |

As etapas 2 e 3 podem andar em paralelo.

## Fase 2: MVP

| Etapa | Resultado esperado | Critério de saída |
|---|---|---|
| 4. Fluxo de ponta a ponta | E-mail → ferramenta de help desk → conector → agentes → política e aprovação → AD → ferramenta de help desk | Resposta confirmada na ferramenta de help desk, sem duplicação, com recuperação de falhas e testes negativos de segurança |
| 5. Validação do produto | Metas do MVP medidas, com custo de IA por chamado e limitações | Resultados reproduzíveis e revisados pela equipe |

As entrevistas do [modelo de negócio](../produto/modelo-negocio.md#validacao-com-clientes) podem começar nesta fase ou antes. Elas não dependem de código.

## Fase 3: Operação na VPS

| Etapa | Resultado esperado | Critério de saída |
|---|---|---|
| 6. Plataforma na VPS | Homologação no ar, com TLS, firewall, segredos protegidos, monitoramento e backup externo diário | Servidor recriado do zero e banco restaurado a partir do backup, com tempo medido |
| 7. Isolamento, chaves e conector local | RF115–RF118 e RNF011 implementados; uma chave por empresa e histórico que só ela abre; executor instalado na rede do cliente | Duas organizações de teste sem acesso cruzado por API, fila, banco, cache, logs ou exportação; cópia do banco ilegível sem as chaves; troca e recuperação de chave testadas; AD acessado sem porta exposta à internet |
| 8. Capacidade | Previsão de 20 empresas por servidor testada | Metas do [teste de capacidade](#teste-de-capacidade) atingidas ou previsão corrigida |

!!! tip "Quando contratar os servidores"
    O contrato de 24 meses começa a contar na compra, e as etapas 1 a 5 não precisam da VPS. Proposta: contratar o KVM 4 na etapa 6 e o KVM 8 antes do teste da etapa 8.

### Teste de capacidade

Simular 20 organizações no servidor que será usado, com a API de IA real ou com o tempo de resposta dela reproduzido.

| Medida | Meta proposta |
|---|---|
| Carga | 420 chamados por hora, o dobro do pico estimado de 210 |
| Duração | 4 horas seguidas |
| CPU média | Até 60%, faixa que a VPS sustenta sem consumir créditos |
| Memória | Até 75% |
| Espera na fila | 95% dos chamados iniciados em até 60 segundos |
| Integridade | Nenhum chamado perdido, duplicado ou visto por outra organização |

O pico considera 70 chamados por empresa por dia, com 15% deles na hora mais movimentada. Corrigir esses números com dados das entrevistas e do piloto. Repetir o teste em cada tipo de servidor: o resultado do KVM 8 não comprova a capacidade do KVM 4.

## Fase 4: Mercado

| Etapa | Resultado esperado | Critério de saída |
|---|---|---|
| 9. Piloto assistido | Uma empresa, depois até três, com contrato, escopo limitado e aprovação humana em toda alteração | 30 dias sem incidente grave; taxa de acerto, horas de suporte e custo por cliente medidos; ao menos uma empresa paga para continuar |
| 10. Expansão | Crescimento gradual até 20 empresas; novos módulos e adaptadores ITSM conforme demanda | A cada 5 empresas, revisar capacidade, suporte e custo; cada fornecedor validado por contrato, integração e controles |

Contratar outro servidor quando a CPU ou a memória passar de 70% no horário de pico por duas semanas, sem esperar chegar a 20 empresas.

## Divisão do trabalho

Quatro frentes, uma por sócio como responsável principal. Nomes a definir pela equipe.

| Frente | Repositório | Primeiras entregas |
|---|---|---|
| Backend e integração com a ferramenta de help desk | `whirlpool` | Contrato ITSM, conector, políticas e auditoria |
| Agentes e IA | `triangulum` | Conjunto de 50 chamados rotulados, comparação de modelos e orquestrador |
| Painel e contato com clientes | `sombrero` | Entrevistas, tela de aprovações e acompanhamento |
| Infraestrutura e segurança | `pinwheel-lab` | Laboratório, VPS, backup, monitoramento e conector local |

## Próximos passos

1. Aprovar o recorte e as metas do MVP.
2. Registrar em ADR a hospedagem em VPS e a escolha do modelo de IA.
3. Montar o conjunto de 50 chamados e comparar modelos por acerto e custo.
4. Subir o laboratório com AD e ferramenta de help desk.
5. Marcar as primeiras entrevistas.

## Limites do roadmap

GPO, remediação de rede e agentes cooperativos só entram após novo recorte e revisão de riscos. O uso por várias empresas depende da etapa 7. Concluir uma etapa não marca automaticamente seus requisitos como concluídos: aplicar a [Definition of Done](definition-of-done.md).

A integração começa por uma única ferramenta de help desk. Zammad, Jira Service Management, ServiceNow e outras entram somente após análise de API, identidade, limites, estados e segurança, sem prazo presumido.

A [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md) vale para todas as etapas: não construir um portal ITSM completo nem transferir o atendimento oficial para a plataforma. Integração direta de e-mail é estudo futuro opcional.
