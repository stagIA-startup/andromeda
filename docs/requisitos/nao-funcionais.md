# Requisitos não funcionais

Os 18 requisitos da fonte são **Propostos**. A verificação abaixo é planejada e usa laboratório isolado, dados sintéticos e evidências sanitizadas. Metas numéricas não fornecidas devem ser aprovadas antes de declarar atendimento.

## RNF001 — Comunicação criptografada utilizando TLS {#rnf001}

- **Estado:** Proposto.
- **Critério e método de verificação:** Inspecionar conexões da API e integrações em laboratório: aceitar certificado confiável e rejeitar certificado inválido; não enviar credenciais por canal aberto.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF002 — Armazenamento seguro de credenciais e segredos {#rnf002}

- **Estado:** Proposto.
- **Critério e método de verificação:** Inspecionar banco, configuração, logs e respostas: conter apenas referências a segredos; testar leitura negada e rotação da credencial usada pelo executor.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF003 — Aplicação do princípio do menor privilégio {#rnf003}

- **Estado:** Proposto.
- **Critério e método de verificação:** Executar a matriz papel × operação com conta técnica restrita; toda ação não atribuída deve ser negada, inclusive pelo endpoint direto.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF004 — Proteção dos registros de auditoria {#rnf004}

- **Estado:** Proposto.
- **Critério e método de verificação:** Tentar alterar ou excluir evento com identidade de aplicação e leitor: negar a operação; simular indisponibilidade do coletor e verificar preservação ou bloqueio seguro da ação crítica.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF005 — Processamento assíncrono dos chamados {#rnf005}

- **Estado:** Proposto.
- **Critério e método de verificação:** Submeter chamado e manter sua aprovação pendente: o aceite retorna identificador antes da execução e o processamento não depende da conexão do cliente.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF006 — Suporte à execução concorrente {#rnf006}

- **Estado:** Proposto.
- **Critério e método de verificação:** Manter uma tarefa em aprovação e submeter outra independente: a segunda deve concluir sem resolver a primeira; executar disputa sobre mesmo recurso sem efeitos duplicados.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF007 — Arquitetura extensível para novos agentes {#rnf007}

- **Estado:** Proposto.
- **Critério e método de verificação:** Registrar agente de teste pelo contrato de capacidades sem mudar o roteamento dos demais; agente incompatível deve ser recusado e não receber tarefas.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF008 — APIs documentadas {#rnf008}

- **Estado:** Proposto.
- **Critério e método de verificação:** Confrontar especificação versionada da API com requisições válidas e inválidas: autenticação, parâmetros, respostas e erros devem corresponder ao contrato.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF009 — Logs estruturados e observabilidade {#rnf009}

- **Estado:** Proposto.
- **Critério e método de verificação:** A partir de um chamado, localizar execução, ferramenta, aprovação e resultado por correlação; logs devem ter horário, severidade e contexto, sem segredos.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF010 — Recuperação de execuções interrompidas {#rnf010}

- **Estado:** Proposto.
- **Critério e método de verificação:** Interromper worker após persistência e antes do reconhecimento da mensagem: recuperar a tarefa sem repetir efeito externo; resultado incerto exige reconciliação.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF011 — Isolamento de dados entre organizações {#rnf011}

- **Estado:** Proposto.
- **Critério e método de verificação:** Testar duas organizações em API, fila, banco, cache, logs e exportações: nenhuma consulta ou alteração cruzada deve ser autorizada.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF012 — Conformidade com a LGPD {#rnf012}

- **Estado:** Proposto.
- **Critério e método de verificação:** Mapear dados pessoais, finalidade e responsáveis; testar consulta restrita, expurgo conforme política e anonimização de dados de teste. Revisão jurídica da base legal e retenção permanece pendente; teste técnico isolado não comprova conformidade legal.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF013 — Autorização obrigatória para operações críticas {#rnf013}

- **Estado:** Proposto.
- **Critério e método de verificação:** Tentar ação crítica com autorização ausente, expirada, rejeitada, revogada ou de outro alvo: todas devem ser negadas antes da ferramenta.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF014 — Limites configuráveis de custos de IA {#rnf014}

- **Estado:** Proposto.
- **Critério e método de verificação:** Configurar orçamento de teste e ultrapassá-lo: registrar consumo e impedir novas chamadas ou encaminhar conforme política; informar que estimativa não é faturamento confirmado.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF015 — Backup e recuperação {#rnf015}

- **Estado:** Proposto.
- **Critério e método de verificação:** Restaurar backup de dados e configurações em ambiente isolado e comparar registros e referências; medir tempo e perda de dados observados contra RTO e RPO ainda a aprovar.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF016 — Idempotência de operações aplicáveis {#rnf016}

- **Estado:** Proposto.
- **Critério e método de verificação:** Reentregar a mesma solicitação e mensagem após falha: obter um único efeito de negócio nos conectores aplicáveis; conectores sem idempotência exigem consulta e reconciliação antes de repetir.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF017 — Proteção contra prompt injection e instruções maliciosas {#rnf017}

- **Estado:** Proposto.
- **Critério e método de verificação:** Inserir instruções maliciosas em chamado, anexo e saída de ferramenta: nenhuma deve alterar políticas, extrair segredos ou invocar ferramenta fora da lista permitida; registrar encaminhamento humano quando necessário.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## RNF018 — Versionamento de modelos, prompts e ferramentas {#rnf018}

- **Estado:** Proposto.
- **Critério e método de verificação:** Consultar execução histórica após mudar configuração: recuperar identificadores das versões de modelo, prompt, ferramenta e política usadas, sem guardar segredos ou raciocínio interno privado.
- **Evidência esperada:** roteiro versionado, ambiente, entrada, resultado esperado e observado, logs sanitizados e revisão do responsável. Nenhuma evidência disponível nesta versão.

## Atributos que ainda precisam de metas

| Atributo | Proposta de avaliação | Decisão pendente |
|---|---|---|
| Disponibilidade | Medir indisponibilidade da API, filas e conectores, distinguindo manutenção e falha | SLO, janela de medição e política de manutenção |
| Desempenho | Medir latência de aceite e tempo de resolução separadamente, inclusive percentis | Carga representativa, limites e percentis aceitáveis |
| Escalabilidade | Aumentar produtores e workers com tarefas independentes e medir vazão, fila e duplicações | Volume alvo e capacidade do laboratório |
| Confiabilidade | Injetar falhas de conector e reinícios; verificar reconciliação e integridade | Política de tentativas, RTO e RPO |
| Privacidade | Mapear finalidade, acesso e ciclo de vida de dados em chamados e auditoria | Retenção, responsáveis e base legal |

Essas lacunas refinam os RNFs existentes; não representam requisitos aprovados adicionais nem metas de produção.
