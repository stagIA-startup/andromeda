# Execução controlada e falhas parciais

**Proposta para a implementação própria da startup.** Detalha RF054–RF068, RF075–RF077, RF095–RF105 e RNF010/RNF016/RNF018. O ITSM continua como fonte oficial do atendimento, conforme a [ADR-001](decisoes/001-integracao-itsm.md).

## Separação entre planejar, autorizar e executar

O modelo interpreta dados não confiáveis e propõe uma lista estruturada de operações. Ele não recebe credenciais, não concede autorização e não executa comandos livres. Validadores determinísticos conferem esquema, catálogo, parâmetros, inventário, identidade e escopo. Só depois o motor de políticas decide sobre execução e aprovação.

Aprovar significa autorizar **um plano específico**, não uma intenção aberta. Vincular a decisão à revisão ou resumo verificável do plano, solicitante, alvo, parâmetros, política e validade. Mudança relevante depois da decisão exige nova avaliação e, quando necessário, nova aprovação. O mecanismo de integridade e o formato de serialização são escolhas de implementação ainda pendentes.

```mermaid
flowchart TD
    I[Evento e contexto ITSM normalizados] --> M[Modelo propõe plano estruturado]
    M --> V[Validar esquema, catálogo e parâmetros]
    V --> P[Motor de políticas]
    P --> D{Decisão}
    D -->|Proibida ou inválida| N[Recusar e registrar]
    D -->|Exige aprovação| A[Persistir plano e aguardar decisão humana]
    A --> H{Tratamento escolhido}
    H -->|Rejeitar| N
    H -->|Manual| T[Transferir à equipe autorizada]
    H -->|Executar| R[Revalidar plano, identidade e estado do alvo]
    D -->|Permitida| R
    R --> Q{Ainda válido?}
    Q -->|Não| N
    Q -->|Sim| E[Executar próxima etapa permitida]
    E --> C[Consultar efeito independentemente]
    C --> S{Resultado}
    S -->|Confirmado; há próxima etapa| R
    S -->|Confirmado; plano concluído| F[Registrar conclusão]
    S -->|Falha ou incerto| K[Interromper e reconciliar]
    K --> T
    F --> O[Publicação pendente no ITSM]
    N --> O
    T --> O
```

Cada etapa passa novamente pelas verificações aplicáveis. Revalidar reduz a janela entre checagem e execução, mas não elimina sozinho uma corrida: usar precondições ou escrita condicional no destino quando suportadas; conflito ou resultado incerto exige reconciliação.

## Contratos internos propostos

| Objeto | Campos e responsabilidade |
|---|---|
| Plano | ID e revisão, referência externa, solicitante validado, objetivo, operações ordenadas e dependências |
| Operação planejada | ID estável, capacidade/versão, alvo e parâmetros, pré-condições, efeito esperado, verificador e reversão suportada |
| Validação | Aceito ou recusado por etapa, motivos, catálogo/política/inventário usados; calculada fora do modelo |
| Decisão de aprovação | Plano/revisão, identidade do aprovador, escopo, horário, validade e justificativa aplicável |
| Resultado por etapa | Não iniciada, em execução, efeito confirmado, falhou ou resultado incerto; tentativas e referências de evidência |
| Resultado agregado | Concluído, falhou, parcial, incerto ou encaminhado ao humano; operações confirmadas e pendentes identificadas |
| Sincronização ITSM | Publicação pendente, confirmada ou em conflito, separada do resultado da ferramenta |

Campos calculados pelo executor, como alvo resolvido, OU autorizada ou identidade técnica, não são confiáveis apenas porque vieram no JSON. Resolver a partir de configuração/inventário autorizado e comparar com o plano aprovado antes de agir.

## Decisão humana e execução manual

| Escolha | Consequência |
|---|---|
| Autorizar execução automática | Libera somente o plano vinculado, após revalidação e dentro do privilégio efetivo do executor |
| Encaminhar para execução manual | Suspende etapas automáticas; técnico assume no fluxo autorizado e registra evidências do efeito |
| Rejeitar | Não executa a operação e registra decisão/justificativa conforme política |

O painel autentica o aprovador e aplica segregação de funções. Flag de linha de comando, texto no ticket, sessão de terminal ou nome do usuário do sistema operacional não substituem esse vínculo de autorização no produto.

Execução manual não é conclusão automática: exigir registro do que foi feito e consulta do estado final quando possível. Mensagens de acompanhamento permanecem no ITSM original.

## Falha parcial e resultado incerto

1. Persistir a intenção de cada etapa e seu identificador antes de chamar a ferramenta.
2. Após a chamada, verificar o efeito no sistema alvo e persistir resultado/evidência.
3. Se uma etapa falhar ou ficar incerta, interromper etapas seguintes do mesmo plano e as dependentes. Tarefas de outros chamados podem continuar.
4. Informar quais efeitos foram confirmados e quais não foram iniciados, falharam ou precisam de reconciliação. Não declarar sucesso integral por código de saída zero.
5. Não reiniciar o plano inteiro. Reconciliar o alvo antes de qualquer retentativa e reavaliar autorização e pré-condições da retomada.

Exemplo sintético: criação de usuário confirmada; criação de grupo falha; associação não iniciada. O resultado agregado é parcial e exige tratamento humano, sem recriar o usuário na retomada. Se ocorrer timeout sem confirmar se o grupo foi criado, registrar essa etapa como incerta e consultar o diretório antes de decidir.

Persistência local e efeito remoto não formam uma transação única. Uma queda entre os dois pode deixar resultado incerto; identificação da operação e verificação independente são necessárias. Garantias concretas dependem de cada conector.

## Reversão e publicação

Backup é pré-condição para mudanças que o perfil de execução assim exigir. Sua existência não comprova que a restauração funcionará. Uma reversão é outra operação controlada, com escopo autorizado e verificação própria; não executar um comando de desfazer livremente sugerido pelo modelo.

Operações irreversíveis ou com reversão não validada precisam ter essa limitação apresentada antes da aprovação. Se a reversão falhar, preservar o estado observado e encaminhar ao humano, sem anunciar recuperação bem-sucedida.

Falha ao publicar o resultado no ITSM retoma apenas a operação de publicação. Não repetir a alteração de infraestrutura que já foi confirmada. Respostas ao funcionário não incluem credenciais, configuração sensível ou detalhes internos desnecessários; a auditoria mantém as referências sanitizadas.

## Aceitação planejada

Testar alteração do alvo após aprovação, revogação entre etapas, colisão de identificador no destino, falha da segunda etapa, queda após efeito remoto e falha de publicação no ITSM. Comparar o estado de cada operação com consulta independente e verificar que a retomada não duplica efeitos.

Ver [LAB015](../infraestrutura/cenarios.md#lab015), [catálogo de autonomia](../seguranca/catalogo-operacoes.md), [aprovações](../seguranca/aprovacoes.md) e [adaptadores ITSM](adaptadores-itsm.md).
