# Modelo de negócio

SaaS B2B que automatiza tarefas repetitivas de TI dentro do ITSM que a empresa já usa, com aprovação humana para o que é sensível.

**Estado:** hipótese. Não há clientes, receita ou validação comercial comprovados nesta documentação. Volumes e capacidade abaixo são premissas a medir.

## Resumo

| Tema | Hipótese atual |
|---|---|
| Cliente inicial | Empresas com equipe de TI pequena que já usam uma ferramenta de help desk e Active Directory |
| Problema | Chamados simples e repetidos ocupam o tempo da equipe |
| Solução | A IA interpreta o chamado, escolhe uma operação do catálogo e executa após validação |
| Diferencial | A empresa mantém seu ITSM; nada roda fora de um catálogo aprovado e auditado |
| Receita | Mensalidade por empresa, com limite de chamados, e taxa de implantação a definir |
| Preço | A validar nas entrevistas |
| Operação | Os quatro sócios desenvolvem, implantam e dão suporte |
| Infraestrutura inicial | VPS, sem compra de hardware |

## Infraestrutura escolhida

Decisão da equipe, registrada em 10/12/2026: começar com servidores VPS em vez de servidor próprio com GPU.

| | KVM 4 | KVM 8 |
|---|---|---|
| vCPU / RAM / disco | 4 / 16 GB / 200 GB NVMe | 8 / 32 GB / 400 GB NVMe |
| Uso proposto | Homologação e piloto | Produção |
| Capacidade esperada | Pelo menos 20 empresas | Pelo menos 20 empresas |

Separar homologação e produção segue a proposta de [ambientes](../infraestrutura/ambientes.md). A capacidade de 20 empresas por servidor é uma **previsão da equipe** e precisa passar pelo teste da [etapa 8 do roadmap](../desenvolvimento/roadmap.md#teste-de-capacidade).

### Onde a IA roda

A VPS executa painel, backend, filas e banco. Ela não tem GPU, por isso a proposta é usar o modelo de IA por **API externa**.

| Opção | Atende 20 empresas? | Consequência |
|---|---|---|
| API externa | Provável, a confirmar no teste | Custo por uso; dados do chamado saem para o fornecedor |
| Modelo local na CPU da VPS | Improvável | No pico chega um chamado a cada 17 s, e só escrever uma resposta curta levaria de 17 a 40 s |
| GPU alugada ou própria | Sim, conforme o modelo | Custo fixo maior; reavaliar com volume ou exigência de privacidade |

A estimativa local considera um modelo de 8 bilhões de parâmetros a 5–12 tokens por segundo e respostas de 200 tokens, sem contar a leitura do chamado. A VPS também reduz a CPU após algumas horas de uso máximo. O fornecedor da API ainda não foi escolhido.

### Proteção dos dados

Diretriz da equipe: os dados de cada empresa ficam criptografados no servidor e só são abertos quando a empresa os acessa. A automação acrescenta uma exceção: **para atender um chamado, a plataforma precisa ler o conteúdo necessário durante o processamento.** O desenho abaixo é uma proposta, ainda não implementada.

| Momento | O que acontece | Quem consegue ler |
|---|---|---|
| Chegada | O conteúdo trafega por TLS e é gravado com a chave da empresa | Plataforma, somente para processar |
| Processamento | O conteúdo é aberto em memória, sem ir para logs | Plataforma e, com API externa, o fornecedor do modelo, que recebe apenas o necessário |
| Conclusão | O texto do chamado é apagado da plataforma; o original continua no ITSM | Empresa, no próprio ITSM |
| Histórico guardado | Os detalhes são fechados com a chave pública da empresa | Somente quem tem a chave privada, que fica com a empresa |

- **Uma chave por empresa**, guardada fora do banco e dos backups. O vazamento do banco sozinho não expõe o conteúdo.
- **Senhas do AD e dos equipamentos** ficam no conector instalado no cliente e não vão para a VPS.
- **Nomes e logins trocados por códigos** antes do envio ao modelo. O conector recoloca os valores reais na hora de executar. A troca em texto livre pode falhar e precisa de teste.
- **Identificadores, horários, operação e status** continuam legíveis pela plataforma, para permitir filas, suporte, auditoria e cobrança.
- **Perda da chave privada** significa perda do histórico detalhado. A empresa precisa guardar uma chave de recuperação.

!!! warning "O que não prometer ao cliente"
    Não afirmar que a plataforma "nunca tem acesso aos dados". Uma invasão do servidor em funcionamento pode expor o que está sendo processado. A afirmação correta é que os dados ficam criptografados quando armazenados e são abertos somente para executar o chamado ou quando a empresa consulta.

## Custos a acompanhar

Os valores ficam em documento interno da equipe. A estimativa deve separar:

| Item | Comportamento |
|---|---|
| Servidores | Fixo; se divide entre as empresas atendidas. Usar o preço de renovação, não o promocional |
| Contador, seguro, backup externo e ferramentas | Fixo |
| Modelo de IA | Cresce com o número de chamados e muda bastante conforme o modelo |
| Implantação e suporte | Cresce com o número de clientes; consome o tempo dos sócios |
| Impostos e vendas | Varia com a receita |

Premissas de volume: 70 chamados por empresa por dia útil e 22 dias por mês. Corrigir com dados das entrevistas e do piloto.

O servidor tende a não ser o maior custo. O que mais muda o resultado é o modelo de IA necessário para acertar e o tempo de suporte por cliente.

## O que precisa existir antes de vender

- **Isolamento entre empresas.** Clientes no mesmo servidor tornam RF115–RF118 e RNF011 obrigatórios antes da segunda empresa, embora o backlog sugira prioridade Could para esses RFs. Ver [requisitos multiempresa](../requisitos/funcionais/multiempresa.md#rf115).
- **Conector local no cliente.** A VPS não alcança o AD da empresa pela internet, e o AD não deve ser exposto. Proposta: um executor instalado na rede do cliente, que inicia a conexão com a plataforma.
- **Limite de consumo.** Teto de chamados e de gasto com IA por empresa (RF119, RF120 e RNF014).
- **Backup próprio.** Cópia diária do banco fora do provedor, com restauração testada. O backup semanal da VPS não basta.
- **Contrato e privacidade.** Dados enviados ao modelo, retenção, responsabilidades, horário de suporte e revisão jurídica de LGPD, inclusive se a API processar dados fora do Brasil.

## Validação com clientes

Entrevistar pelo menos 10 equipes de TI antes de fixar preço e segmento:

1. Quantos chamados vocês recebem por dia e quais mais se repetem?
2. Quanto tempo cada um desses chamados consome?
3. Qual ITSM e qual diretório vocês usam?
4. Quais ações vocês deixariam uma IA executar? Quais exigiriam aprovação?
5. O conteúdo do chamado pode ser processado por um serviço externo?
6. Aceitariam instalar um conector na rede de vocês?
7. Quem decide a compra e quanto pagam hoje por ferramentas ou suporte?

**Sinal proposto para seguir:** três empresas aceitam um piloto e pelo menos uma aceita pagar por ele.

## Riscos principais

| Risco | Como reduzir |
|---|---|
| Ação errada na rede do cliente | Catálogo fechado, aprovação, verificação do efeito e seguro |
| Queda do servidor afeta todos os clientes | Monitoramento, backup externo e recuperação testada |
| API de IA indisponível ou mais cara | Contrato interno que permita trocar de modelo; chamado segue para o técnico |
| Suporte ocupa todo o tempo dos sócios | Medir horas por cliente no piloto antes de crescer |

## Decisões que faltam

Envio de dados mínimos e codificados a uma API externa, fornecedor do modelo de IA, guarda e recuperação das chaves, prazo de retenção, nome comercial, segmento prioritário, preço final, taxa de implantação, contrato e níveis de serviço.
