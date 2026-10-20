# E-mail de testes e ITSM externo

O laboratório `pinwheel-lab` usará o **GLPI como sistema externo de atendimento**. O GLPI coleta e-mails sintéticos e cria os chamados; a plataforma de IA não acessa a caixa de suporte. Esta página é um roteiro proposto, ainda não executado e sem Compose completo implementado.

## Fluxo de ponta a ponta

```mermaid
flowchart TD
    U[Funcionário de teste] -->|E-mail sintético| M[Servidor de e-mail local]
    M -->|Coletor do GLPI via IMAP seguro| G[GLPI cria o chamado oficial]
    G --> C[Conector ITSM: polling ou webhook disponível]
    C --> B[Backend normaliza, deduplica e valida identidade]
    B --> O[Orquestrador]
    O --> A[Agente especializado]
    A --> P[Motor de políticas]
    P --> D{Decisão de política}
    D -->|Negada| N[Interromper e encaminhar para humano]
    D -->|Exige aprovação| H[Painel administrativo e decisão humana]
    H --> R[Revalidar autorização e escopo]
    D -->|Permitida| R
    R --> A2{Autorização válida?}
    A2 -->|Não| N
    A2 -->|Sim| E[Execução controlada]
    E --> V[Verificação independente]
    V --> T[Registrar resultado e publicação pendente]
    N --> T
    T --> C2[Conector publica resposta ou transição]
    C2 --> G2[Mesmo chamado no GLPI]
    G2 --> F[Usuário consulta o GLPI]
    G2 -->|Notificação configurada pelo GLPI| M
```

Rejeição ou ausência de autorização não chega ao executor. A publicação pode informar encaminhamento humano sem alegar sucesso. Enquanto aguarda aprovação, outros chamados independentes continuam sendo processados.

## Ambiente sem caixa corporativa real

Usar **GreenMail** como servidor de testes: ele oferece SMTP e IMAP em ambiente isolado, sem encaminhar mensagens a servidores reais. O [projeto oficial](https://greenmail-mail-test.github.io/greenmail/) documenta imagem Docker, usuários e TLS.

| Item | Configuração proposta de laboratório |
|---|---|
| Servidor de e-mail | Container GreenMail com versão/digest fixados após validação, na rede privada do GLPI |
| Nome interno | `mail-test`, resolvido somente no laboratório |
| Domínio de e-mail | `empresa.test`, exemplo exclusivo de teste; sem MX público |
| Caixa de suporte | `chamado@empresa.test`, credencial sintética definida localmente |
| Funcionário | `funcionario@empresa.test`, associado a usuário sintético conhecido no GLPI e ao diretório de testes |
| Entrada de mensagem | Cliente de teste no mesmo segmento envia por SMTP seguro, sem infraestrutura de entrega externa |
| Coleta pelo GLPI | IMAPS em `mail-test:3993`, com usuário configurado e pasta `INBOX` |
| Notificações do GLPI | SMTPS em `mail-test:3465`, se habilitadas para testar o retorno ao funcionário |
| Dados | Mensagens, anexos e identidades sintéticos; nenhuma caixa Gmail, Microsoft 365 ou credencial corporativa |

O endereço corporativo real `chamado@empresa.com.br` é apenas exemplo do fluxo de uma empresa. **Não enviar mensagens a ele no laboratório.** Utilizar somente `empresa.test` e o servidor local.

## Preparar o serviço de testes

1. Selecionar e fixar imagem GreenMail compatível com o ambiente. Criar rede Docker privada compartilhada apenas entre GLPI, servidor de e-mail e cliente de testes, sem publicação das portas de e-mail na internet.
2. Cadastrar as duas caixas sintéticas antes do teste, com credenciais locais. Configurar explicitamente usuários e autenticação; não usar o modo de autenticação desabilitada da imagem como prova de identidade corporativa.
3. Configurar um certificado de laboratório com nome `mail-test`, usando keystore PKCS12 próprio e CA confiável para GLPI e cliente de testes. O GreenMail permite substituir o certificado via `greenmail.tls.keystore.file` e `greenmail.tls.keystore.password`; guardar esses valores/referências fora do Git e dos logs.
4. Validar TLS e acesso IMAPS/SMTPS entre os componentes. Não desativar validação de certificado para fazer a demonstração passar.
5. Configurar o cliente sintético para enviar a `chamado@empresa.test` e verificar a presença da mensagem por IMAP com a conta de suporte.

O servidor, as portas e a CA são exemplos de preparação, não uma infraestrutura já criada. Documentar a configuração efetiva e suas versões em `pinwheel-lab`. Antes de remover ou recriar o servidor de teste, exportar apenas as evidências sanitizadas necessárias; retenção durável de mensagens precisa de configuração específica.

## Configurar a coleta no GLPI

O [guia oficial de coletores](https://help.glpi-project.org/receivers/collect_and_convert_mail_into_tickets.md) descreve receivers, regras e a ação automática `mailgate`. Os nomes de menus podem variar conforme versão e idioma.

1. Criar usuários e uma entidade sintéticos no GLPI; associar o solicitante conhecido a `funcionario@empresa.test`. Remetente não verificado ou desconhecido deve exigir revisão antes de ação sensível.
2. Em Configuração → Coletores/Receivers, cadastrar a caixa de suporte com servidor `mail-test`, protocolo IMAP seguro, porta `3993`, pasta `INBOX` e login de suporte. A senha é configurada apenas localmente.
3. Definir a regra de coleta para encaminhar a mensagem à entidade de laboratório. Revisar limites de anexos e regras para remetentes e mensagens recusadas.
4. Ativar e agendar a ação automática `mailgate` com o mecanismo da instalação escolhida. Confirmar a execução sem depender de alguém navegar na interface do GLPI; registrar a periodicidade usada no teste.
5. Enviar mensagem sintética identificada por um assunto/correlação únicos e confirmar o ticket criado no GLPI, com solicitante e conteúdo esperados. Guardar o ID externo e a referência da mensagem.
6. Se for testar notificações, configurar o GLPI para enviá-las ao servidor local e verificar a caixa sintética do funcionário. Isso é diferente de a IA ler ou enviar e-mail diretamente.

## Conectar à automação

Criar identidade técnica com escopo mínimo na API do GLPI e referência de segredo fora do Git. Selecionar a versão da API e validar permissões de consulta, resposta e transição. No primeiro roteiro, usar **consulta periódica** com paginação e checkpoint; testar webhook separadamente quando a versão e configuração suportarem origem autenticada.

O backend recebe somente dados normalizados do conector e resolve a identidade corporativa antes da ferramenta sensível. O fluxo interno mantém a chave da integração e do ticket, as aprovações e a auditoria. Respostas públicas e notas privadas precisam de mapeamento validado; não converter uma em outra silenciosamente.

Após efeito confirmado no AD ou em outro alvo, publicar o resultado no ticket original e consultá-lo pela API ou pela interface do GLPI. Se a publicação falhar, retomar a outbox; não criar outra conta nem repetir a mudança de infraestrutura.

## Aceitação planejada

| Etapa | Verificação independente | Evidência esperada |
|---|---|---|
| E-mail → GLPI | Mensagem sintética coletada gera um ticket no GLPI | Referência da mensagem, resultado de `mailgate` e ID externo |
| GLPI → backend | Polling ou webhook gera vínculo normalizado com uma execução elegível | Evento, chave externa e checkpoint/inbox |
| Identidade | Usuário externo corresponde à identidade sintética autorizada | Referências e decisão de validação, sem dados sensíveis |
| Aprovação | Antes da decisão, o alvo não muda; rejeição não executa | Pedido, decisão e consulta ao alvo |
| Execução | Efeito esperado encontrado no sistema alvo | Consulta independente com ID da operação |
| Retorno ao GLPI | Mesma referência contém resposta e transição permitida | Consulta do ticket e ID externo do comentário |
| API indisponível | Eventos e publicações retomam sem repetir efeito | Tentativas, checkpoint e consulta após recuperação |
| Duplicata e conteúdo malicioso | Reentrega não duplica ação; texto/anexo não concede privilégio | Recusas, eventos de deduplicação e estado inalterado no teste negativo |
| Auditoria | Uma execução é reconstruível do e-mail ao resultado | Trilha sanitizada e referências externas |

Todos os cenários estão planejados. O laboratório valida integração; não comprova suporte comercial aos demais ITSM. Ver [RF001–RF015](../requisitos/funcionais/chamados.md) e [LAB011–LAB013](cenarios.md#lab011).
