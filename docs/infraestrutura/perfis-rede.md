# Perfis de execução para equipamentos de rede

**Proposta**, detalhando RF029–RF040 e RNF003/RNF016. Os materiais externos ilustram diferenças entre plataformas como VyOS e ExtremeXOS; isso não comprova suporte da startup a esses equipamentos ou versões.

## Perfil por fabricante e versão

| Elemento do perfil | Regra proposta |
|---|---|
| Identidade do alvo | ID do inventário, fabricante, versão homologada, endereço de gerência e referência da credencial |
| Identidade de conexão | Verificação da chave/certificado do equipamento por origem confiável; mudança inesperada bloqueia conexão |
| Capacidade permitida | Operações tipadas e parâmetros delimitados, alinhados ao catálogo de autonomia |
| Modo de execução | API, sessão não interativa ou sessão controlada, conforme comportamento validado da plataforma |
| Modelo de alteração | Configuração candidata/commit quando suportado, ou mudança imediata explicitamente declarada |
| Persistência da mudança | Como salvar e verificar persistência, sem presumir que todos os fabricantes usam o mesmo comando |
| Limites | Duração, quantidade de operações, volume de saída e concorrência sobre o recurso |
| Backup e restauração | Procedimento, proteção, verificação e limitações demonstradas no laboratório |
| Verificação de efeito | Consulta independente que confirma o estado esperado e a conectividade/serviço relevante |
| Falhas | Códigos, respostas estruturadas e mensagens conhecidas, sem tratar ausência de erro textual como prova suficiente |

Não implementar um executor genérico que aceite comandos arbitrários só porque o fabricante não tem perfil. Plataforma ou versão não homologada fica sem alteração automática e é encaminhada à equipe técnica. Exceção de protocolo ou criptografia depende de avaliação específica, não de ativação automática de compatibilidade.

## Preparação e simulação

1. Resolver alvo pelo inventário autorizado e conferir fabricante/versão e identidade da conexão.
2. Gerar plano com capacidade, parâmetros, impacto, pré-condições, verificador e reversão suportada.
3. Simular o plano, mostrando as operações que seriam enviadas sem executar efeitos no equipamento. A simulação não deve abrir sessão de escrita nem buscar segredos para exibi-los.
4. Validar autorização, plano e estado atual antes da execução. A simulação não equivale à aprovação nem substitui o teste no dispositivo de laboratório.
5. Verificar caminhos de gerência, tempo limite e procedimento humano para recuperar acesso caso a mudança interrompa a conexão.

Comandos de controle de sessão, paginação, commit e salvamento pertencem ao executor do perfil. O modelo não deve poder inserir comandos extras de shell, controle de terminal ou mudança da própria identidade técnica.

## Backup como pré-condição

Para alterações cujo perfil exige backup, obter e validar a cópia antes de modificar o recurso. Conteúdo vazio, falha de leitura, alvo divergente ou erro na proteção do arquivo impede a alteração. Identificar dispositivo, instante e versão de configuração; armazenar com acesso restrito, retenção e integridade verificáveis.

Configuração de backup pode conter segredos, mesmo quando comandos de diagnóstico não os exibem. Não anexar o arquivo bruto ao ITSM nem ao contexto do modelo. A auditoria registra uma referência autorizada e o resultado da verificação, sem divulgar seu conteúdo ou localização sensível ao funcionário.

Perfil sem backup/restauração demonstrados não deve fazer mudança que exija esse controle. Exibir um texto de desfazer no plano não comprova reversibilidade; uma restauração precisa de teste próprio, autorização e confirmação de efeito.

## Execução e resultado

Diferentes equipamentos podem exigir uma operação por sessão ou permitir um conjunto transacional. Validar essas características em laboratório antes de habilitar um perfil. Interromper no primeiro erro ou resultado incerto e registrar quais efeitos foram confirmados.

Código de saída zero ou ausência de mensagem conhecida de erro não bastam para declarar sucesso. Uma nova consulta deve confirmar os atributos esperados no recurso e, quando aplicável, a saúde do serviço afetado. Se a conexão cair após uma mudança, não reenviar o plano sem reconciliar o estado.

Falha parcial ou reversão malsucedida segue o [ciclo de execução controlada](../arquitetura/execucao-controlada.md). A resposta pública no ITSM resume o resultado sem comandos sensíveis, credenciais ou configuração completa.

## Aceitação planejada

| Cenário | Resultado esperado |
|---|---|
| Simulação de mudança | Plano inspecionável e nenhum efeito externo |
| Chave/certificado do alvo mudou | Conexão bloqueada antes de consulta ou alteração |
| Consulta revela configuração sensível | Aplica a política específica, mesmo sendo leitura |
| Backup falha | Nenhum comando de alteração é enviado |
| Plataforma sem perfil homologado | Nenhuma execução arbitrária pelo caminho genérico |
| Ferramenta retorna sucesso, mas estado não mudou | Resultado não é declarado concluído |
| Segunda etapa falha ou gerência fica inacessível | Interrompe e reconcilia, sem repetição cega |
| Restauração autorizada | Estado é confirmado independentemente, ou falha é encaminhada ao humano |

Ver [LAB018](cenarios.md#lab018), [catálogo de operações](../seguranca/catalogo-operacoes.md) e [módulo de rede](../modulos/equipamentos-rede.md). Nenhum teste de dispositivo foi executado nesta entrega documental.
