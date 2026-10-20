# Aprendizados do protótipo acadêmico

## Origem e limite de uso

A equipe forneceu sete arquivos sobre o TCC que inspirou a ideia. Eles foram lidos como referências externas para identificar comportamentos, limitações e cenários de teste. A documentação da startup foi redigida para sua implementação independente; nenhum script, log bruto, credencial ou configuração operacional desses arquivos foi importado para o repositório.

Esta análise é documental e estática. Não houve acesso ao laboratório do TCC, execução dos scripts ou verificação independente dos efeitos relatados. Código recebido, relato de teste e capacidade implementada na startup são categorias diferentes. Os requisitos do produto continuam Propostos.

## Materiais consultados

Os nomes abaixo identificam os arquivos fornecidos, que não são distribuídos junto deste portal. Os resumos omitem nomes pessoais, contas, endereços de rede e segredos.

| Material | Evidência disponível para análise | Limite da conclusão |
|---|---|---|
| `Proposta_Estagiario_TI_Claude.txt` | Proposta de papéis, autonomia e supervisão | Intenção de projeto, não comprovação de execução |
| `Relatorio_Completo_Claude_na_Rede.txt` | Relato técnico de arquitetura, operações, riscos e pendências | Afirmações do relatório não foram reproduzidas por esta análise |
| `claude-atendimento.txt` | Código textual de atendimento integrado ao GLPI | Permite inspecionar fluxo, autoria, limites e aprovação; não comprova implantação atual |
| `claude-ad.txt` | Código textual de planejamento e operações de diretório | Permite inspecionar validação e parada por etapa; não comprova efeito no AD |
| `claude-rede.txt` | Código textual de inventário, planejamento, conexão e execução por plataforma | Não comprova suporte universal nem teste completo nos equipamentos |
| `claude-monitor.txt` | Código textual de regras de monitoramento e integração ITSM | Regras inspecionáveis; execução real e disponibilidade não verificadas |
| `log-atendimento.txt` | Registro textual de interações e decisões atribuídas ao laboratório | Não é evidência independente, completa ou sanitizada para publicação |

## O que os materiais relatam

| Área | Situação descrita na referência externa | Como tratar na startup |
|---|---|---|
| Atendimento | Relatos e registros de respostas, pedidos de aprovação e encaminhamento no GLPI | Usar como inspiração de cenário; validar nosso próprio conector e política |
| Usuários e grupos | Relatos de criação e associação; há registro de etapa manual em um dos fluxos | Não inferir automação ponta a ponta em todos os casos; exigir evidência própria por operação |
| GPO | Código e catálogo de demonstração; relatório informa ausência de teste real de criação de GPO | Manter como capacidade proposta, dependente de teste e revisão |
| Rede | Relatos de testes pontuais de acesso/configuração; testes completos de atendimento ainda estavam pendentes no relatório | Não promover diagnóstico ou mudança automática a suporte comprovado |
| Monitoramento | Relatório informa monitor desligado e testes com simulações/stubs | Usar testes simulados como referência de método, sem declarar integração real concluída |

O laboratório acadêmico descrito utiliza Samba AD. O laboratório proposto da startup mantém Windows Server com AD DS em VM. Uma referência não comprova equivalência de integração, protocolos ou comportamento entre essas implementações; a escolha e os testes continuam próprios do produto.

## Aprendizados incorporados como propostas

| Aprendizado | Especificação do produto |
|---|---|
| Separar leitura comum, leitura sensível e alteração | [Catálogo de operações e autonomia](../seguranca/catalogo-operacoes.md) |
| Plano estruturado, validação externa à IA, revalidação e resultado por etapa | [Execução controlada e falhas parciais](../arquitetura/execucao-controlada.md) |
| Autoria, visibilidade, acompanhamento e limite de interações | [Continuidade da conversa no ITSM](../modulos/conversas-itsm.md) |
| Coleta e regras determinísticas, confirmação e dados desconhecidos | [Monitoramento](../modulos/monitoramento.md) |
| Inventário, perfis por plataforma, simulação e backup | [Perfis de execução de rede](../infraestrutura/perfis-rede.md) |

## Limitações que não viram padrão do produto

Os materiais contêm comportamentos que conflitam com o desenho da startup: publicação de senha temporária no atendimento, identidade administrativa ampla no diretório, decisão operacional por terminal e fechamento de chamados humanos por recuperação de conectividade ou retirada do monitoramento. São limitações de referência, não políticas aprovadas para o produto.

Na startup, manter entrega de segredo por canal separado, privilégio delegado no alvo, aprovação autenticada vinculada ao plano, verificação independente e respeito ao atendimento humano no ITSM. Prompt, JSON válido, regex, flag de execução ou simples ausência de ferramenta no modelo não comprovam isoladamente segurança ou conclusão correta.

## Registro de evidências próprias

Vincular cada requisito a revisão do código próprio, ambiente, configuração/política, caso de teste e resultado observado com consulta independente. Sanitizar evidências antes de qualquer publicação. Não usar nomes, endereços, grupos, versões antigas ou parâmetros operacionais do TCC como configuração padrão da startup.

A [Definition of Done](definition-of-done.md) continua sendo o critério de conclusão. Os novos [cenários de laboratório](../infraestrutura/cenarios.md#lab014) estão planejados e não executados.
