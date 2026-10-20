# Laboratório de Infraestrutura Corporativa

**Estado:** desenho proposto, não provisionado por este repositório. Use rede separada da produção e dados sintéticos. Hipervisor, versões, capacidade e endereçamento serão definidos pela equipe.

| Componente | Forma proposta | Objetivo |
|---|---|---|
| Windows Server com AD DS e DNS | Máquina virtual | Domínio e OU de testes com delegação mínima |
| Cliente Windows (ao menos uma VM) | Máquina virtual associada ao domínio | Confirmar comportamento de conta e política |
| GLPI e seu banco compatível | Docker Compose quando suportado | ITSM externo e fonte oficial dos chamados |
| E-mail sintético local | Container GreenMail, proposta a validar | Caixa coletada pelo GLPI, sem caixa corporativa real |
| Zabbix, banco e componentes compatíveis | Docker Compose | Métricas e eventos controlados |
| Backend, agentes e workers | Serviços ou containers conforme implementação futura | Orquestrar e executar tarefas autorizadas |
| Equipamento de rede ou simulador | Segmento isolado | Diagnóstico e mudanças controladas |

Windows Server com AD DS é uma VM, **não um container Docker**. AD DS e cliente dependem de licenciamento e recursos a confirmar.

## Sequência de preparação proposta

1. Definir rede isolada, acesso administrativo e plano de backup e restauração compatível com AD DS. Não usar reversões arbitrárias de snapshots do controlador de domínio como procedimento de recuperação.
2. Instalar Windows Server, configurar domínio e criar OU, usuários e grupos sintéticos.
3. Associar cliente Windows ao domínio e validar DNS e sincronização de horário.
4. Implantar GLPI, e-mail sintético local e Zabbix com versões compatíveis e persistência separada; configurar coleta pelo GLPI.
5. Criar identidades técnicas restritas e cadastrar apenas referências a segredos nos conectores; validar o vínculo do solicitante externo à identidade corporativa de teste.
6. Integrar backend e agentes quando suas implementações estiverem disponíveis.
7. Executar cenários positivos, negativos, falhas e recuperação, preservando evidências sanitizadas.

## Roteiros de demonstração planejados

- Criar usuário aprovado e confirmar por consulta independente ao AD e teste controlado no cliente.
- Solicitar associação a grupo restrito; provar ausência de efeito antes da aprovação e efeito após revalidação.
- Enviar e-mail sintético ao servidor local; GLPI coleta e cria o chamado; o conector normaliza, a IA processa sob política e a resposta retorna ao mesmo chamado externo.
- Induzir indisponibilidade, gerar evento no Zabbix e associar o chamado ao diagnóstico.
- Negar operação fora do escopo, rejeitar pedido e simular timeout sem repetir efeito indevidamente.

Não conecte o laboratório a diretórios ou equipamentos de produção. Nenhum roteiro desta página foi executado nesta entrega.


## Serviços e responsabilidades

| Bloco | Execução proposta | Uso no laboratório |
|---|---|---|
| Windows Server | VM com AD DS e DNS | Domínio, OUs, contas sintéticas, grupos e GPO |
| Cliente Windows | VM associada ao domínio | Autenticação, políticas, recursos e eventos |
| Cliente Linux opcional | VM, se houver recursos | Testes de conectividade, serviços e monitoramento |
| GLPI | Containers e banco compatível com a versão escolhida | ITSM oficial do laboratório: coleta de e-mail, chamados, SLA, notificações e API |
| E-mail de testes | Container GreenMail com SMTP/IMAP seguros | Mensagens sintéticas para coleta pelo GLPI, sem acesso pela IA |
| Zabbix | Containers com servidor, interface e banco compatíveis | CPU, memória, disponibilidade, alertas e eventos de Windows/Linux |
| FastAPI | Container de backend | APIs de automação, adaptadores ITSM, autorização e serviços de execução |
| Next.js | Container de frontend | Supervisão de agentes, integrações, execuções e aprovação administrativa |
| Orquestrador e agentes | Processos Python ou containers | Classificação, delegação e ferramentas permitidas |
| PostgreSQL | Container com persistência | Estado da plataforma, políticas, aprovações e auditoria |
| Redis e workers | Containers separados | Fila de tarefas e execução assíncrona |
| Motor de políticas | Componente de backend com checagem no executor | Autorizar cada operação e revalidar retomadas |

FastAPI, Next.js, PostgreSQL e Redis compõem a **stack proposta**, ainda sujeita a validação. O banco do GLPI não deve ser substituído automaticamente por PostgreSQL; cada serviço precisa de banco oficialmente compatível com sua versão.

## Execução local da plataforma proposta

O futuro Compose de `pinwheel-lab` deverá separar frontend, API, orquestrador, workers, banco e fila, além dos serviços GLPI, e-mail sintético e Zabbix. Primeiro validar persistência e dependências; depois configurar referências a segredos e endpoints privados das VMs; por último habilitar os executores e os cenários sintéticos.

Nenhum comando de subida da plataforma é fornecido como funcional: o código e o Compose ainda não estão neste repositório. O comando de MkDocs executa somente este portal. A [organização Docker](docker.md) define critérios para a entrega futura.

## Capacidade e hospedagem

| Decisão | Informação necessária |
|---|---|
| Host local | Sistema operacional, CPU, RAM, armazenamento e suporte à virtualização |
| Execução reduzida | Quais VMs e serviços podem rodar por etapas |
| Execução simultânea | Memória disponível após reservar recursos ao sistema hospedeiro |
| Modelos de IA | API externa ou execução local, com impacto em RAM/GPU e privacidade |
| Equipe distribuída | Laboratórios individuais reproduzíveis ou host compartilhado com acesso privado |

Estimativas do `orienta.md` são referências de planejamento, sem constituir mínimos oficiais. Dimensionar e medir no hardware disponível antes de escolher execução simultânea. O laboratório permanece separado da rede doméstica ou corporativa real.

## Próximas leituras

- [E-mail de testes e ITSM externo](email-testes.md): preparação, coleta pelo GLPI e fluxo de ponta a ponta.
- [Rede e topologia](rede.md): DNS, portas, rotas e isolamento.
- [Fluxos de integração](fluxos.md): AD, GLPI, Zabbix e aprovação.
- [Cenários de teste](cenarios.md): pré-condições, passos e evidências.

Para recuperação do controlador de domínio, seguir os procedimentos compatíveis com a plataforma escolhida; consulte [Microsoft: virtualização de controladores de domínio](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/virtualized-domain-controllers-hyper-v).

## Controles operacionais a demonstrar

Os cenários [LAB014–LAB018](cenarios.md#lab014) acrescentam testes próprios de catálogo de autonomia, falha parcial, continuidade de conversa, observações incertas de monitoramento e perfis de rede. Todos permanecem planejados.

Os materiais acadêmicos consultados descrevem outro ambiente, com Samba AD. Isso não substitui a validação do Windows Server com AD DS em VM proposto aqui. As [referências externas](../desenvolvimento/referencias-externas.md) distinguem código recebido, relatos de execução e evidência ainda necessária para a startup.
