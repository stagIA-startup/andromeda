# Tarefa: Criar a documentação técnica do projeto Andromeda

Você é um engenheiro de software especializado em arquitetura de sistemas, engenharia de requisitos, sistemas multiagentes e documentação técnica.

Sua tarefa é estruturar e implementar a documentação do projeto no repositório `andromeda`, utilizando **MkDocs com Material for MkDocs**.

## 1. Contexto do projeto

Estamos desenvolvendo uma plataforma de gerenciamento de infraestrutura de TI baseada em inteligência artificial, com uma arquitetura multiagente.

O objetivo é criar agentes especializados capazes de executar atividades normalmente realizadas por equipes de suporte e infraestrutura de TI.

O projeto tem dois objetivos:
- Servir como base para pesquisa e desenvolvimento acadêmico (TCC).
- Evoluir futuramente para um produto comercial (startup SaaS B2B).

### Funcionalidades previstas

- Gestão automatizada de chamados.
- Criação e gerenciamento de usuários no Active Directory.
- Atribuição e revogação de permissões.
- Gerenciamento de políticas de grupo (GPO).
- Gerenciamento de equipamentos de rede.
- Monitoramento da infraestrutura.
- Diagnóstico de incidentes.
- Orquestração de agentes especializados.
- Aprovação humana de operações restritas.
- Painel administrativo para supervisão da IA.
- Auditoria das ações executadas.
- Integração com sistemas externos.

### Estado atual

Já existem protótipos ou implementações iniciais capazes de:
- Responder chamados utilizando IA.
- Criar contas de usuários.
- Gerenciar equipamentos de rede.

Essas capacidades ainda precisam ser integradas, verificadas e documentadas. Não assuma que estão prontas para produção.

## 2. Fluxo principal de funcionamento

1. Um usuário abre um chamado.
2. A plataforma recebe e registra a solicitação.
3. Um agente orquestrador analisa e classifica o chamado.
4. O chamado é encaminhado para o agente especializado.
5. O sistema verifica as permissões necessárias.
6. Caso seja necessária aprovação, a tarefa fica suspensa e é encaminhada ao administrador.
7. Enquanto aguarda aprovação, o sistema continua processando outros chamados.
8. Após aprovação, o sistema revalida as permissões e executa a operação.
9. O resultado é verificado e registrado.
10. O usuário recebe uma resposta e o chamado é encerrado quando cabível.

Em caso de rejeição, falha ou ausência de autorização, o sistema deverá interromper ou encaminhar a operação para tratamento humano.

## 3. Estrutura da documentação

Crie a seguinte estrutura inicial:

```text
docs/
├── index.md
├── visao-geral/
│   ├── apresentacao.md
│   ├── objetivos.md
│   ├── escopo.md
│   └── stakeholders.md
├── requisitos/
│   ├── funcionais.md
│   ├── nao-funcionais.md
│   ├── regras-negocio.md
│   ├── casos-de-uso.md
│   └── matriz-rastreabilidade.md
├── arquitetura/
│   ├── visao-geral.md
│   ├── multiagentes.md
│   ├── orquestrador.md
│   ├── integracoes.md
│   ├── fluxos.md
│   └── decisoes/
├── modulos/
│   ├── chamados.md
│   ├── active-directory.md
│   ├── equipamentos-rede.md
│   ├── monitoramento.md
│   └── painel-administrativo.md
├── seguranca/
│   ├── autenticacao.md
│   ├── autorizacao.md
│   ├── aprovacoes.md
│   └── auditoria.md
├── infraestrutura/
│   ├── laboratorio.md
│   ├── docker.md
│   └── ambientes.md
├── desenvolvimento/
│   ├── tecnologias.md
│   ├── repositorios.md
│   └── roadmap.md
└── produto/
    ├── mvp.md
    └── modelo-negocio.md
```

## 4. Engenharia de requisitos

Documente os requisitos funcionais utilizando identificadores únicos, por exemplo, RF001, RF002 e RF003.

Organize os requisitos por módulos:
1. Gestão de chamados.
2. Active Directory e identidades.
3. Equipamentos de rede.
4. Monitoramento.
5. Orquestração de agentes de IA.
6. Painel administrativo.
7. Segurança e permissões.
8. Auditoria e relatórios.
9. Configuração multiempresa.

Cada requisito deverá conter, sempre que possível:
- Identificador.
- Nome.
- Descrição.
- Prioridade.
- Critério de aceitação.
- Estado de implementação.

Separe requisitos confirmados das propostas de expansão. Não apresente requisitos sugeridos como decisões já aprovadas.

Documente também os requisitos não funcionais, incluindo segurança, disponibilidade, desempenho, escalabilidade, observabilidade, privacidade e confiabilidade.

## 5. Arquitetura

Documente uma arquitetura de referência com:
- Frontend e painel administrativo.
- Backend e APIs.
- Agente orquestrador.
- Agentes especializados.
- Motor de políticas e aprovações.
- Executores de ferramentas.
- Banco de dados.
- Filas de processamento.
- Serviços de auditoria e monitoramento.

Utilize diagramas Mermaid para representar a arquitetura, os fluxos de chamados e as solicitações de aprovação.

Trate a arquitetura como proposta, não como implementação já concluída.

## 6. Laboratório de testes

Documente um ambiente de laboratório isolado, contendo:
- Windows Server em máquina virtual, com Active Directory.
- Máquina cliente Windows associada ao domínio.
- GLPI para gerenciamento de chamados.
- Zabbix para monitoramento.
- Docker Compose para os serviços compatíveis.
- Integrações com agentes de IA.

O laboratório deverá permitir testar operações de criação de usuários, concessão de permissões, abertura de chamados, monitoramento e diagnóstico.

Não descreva Windows Server com AD DS como um container Docker.

## 7. Repositórios relacionados

Documente a organização proposta:

- `andromeda`: documentação.
- `whirlpool`: backend e APIs.
- `sombrero`: frontend e painel administrativo.
- `triangulum`: orquestração multiagente.
- `centaurus`: integrações, futuramente.
- `cartwheel`: monitoramento, futuramente.
- `pinwheel-lab`: infraestrutura e laboratório de testes.

Esses nomes são identificadores internos de repositórios e não representam necessariamente os nomes comerciais dos produtos.

## 8. Configuração do MkDocs

Configure o Material for MkDocs com:
- Idioma português brasileiro.
- Tema claro e escuro.
- Navegação lateral.
- Busca integrada.
- Suporte a Mermaid.
- Abas e blocos de código.
- Navegação organizada por módulos.
- Sumário de páginas.
- Links internos consistentes.

Crie `mkdocs.yml`, `requirements.txt`, `.gitignore` e um README com instruções para instalar e executar a documentação localmente.

Não configure publicação pública ou GitHub Pages neste momento.

## 9. Qualidade e validação

- Escreva toda a documentação em português brasileiro.
- Utilize linguagem técnica e objetiva.
- Não invente funcionalidades implementadas.
- Diferencie claramente funcionalidades existentes, planejadas e propostas.
- Identifique lacunas e decisões pendentes.
- Evite páginas vazias ou textos genéricos.
- Não inclua credenciais ou informações sensíveis.
- Verifique se a navegação e os links funcionam.
- Execute `mkdocs build --strict` e corrija os problemas encontrados.
- Preserve arquivos existentes e evite sobrescrever conteúdo relevante sem necessidade.

## 10. Resultado esperado

Ao final, o repositório deverá conter uma primeira versão coerente da documentação técnica, navegável localmente, com requisitos, arquitetura, fluxos, módulos, segurança, infraestrutura e planejamento.

Apresente um resumo dos arquivos criados, das decisões assumidas e das informações que ainda precisam ser confirmadas pela equipe.