# Andromeda

Portal de documentação técnica da plataforma de automação inteligente de TI com IA e sistemas multiagentes, integrada ao ITSM que a empresa já utiliza. A ideia nasceu em um TCC; a startup terá implementação própria, **sem reutilizar código do trabalho acadêmico**.

O ITSM externo mantém os chamados oficiais, SLA, notificações e interface do funcionário. A plataforma mantém execuções, políticas, aprovações e auditoria; conectores são propostas, sem suporte implementado declarado. Veja a [ADR-001](docs/arquitetura/decisoes/001-integracao-itsm.md).

Este repositório executa a documentação. Backend, frontend, agentes e infraestrutura corporativa estão descritos como propostas de componentes separados.

## Pré-requisitos

- Git para clonar o repositório.
- Python 3.11 ou superior, com `pip` e suporte a `venv`.
- Navegador para acessar a documentação local.

Docker, Node.js e Windows Server não são necessários para executar o MkDocs.

## 1. Clonar o repositório

```bash
git clone https://github.com/stagIA-startup/andromeda.git
cd andromeda
```

Se já estiver no repositório, siga para a instalação. Use uma conta autorizada caso o GitHub solicite autenticação.

## 2. Criar o ambiente e instalar o MkDocs

### Linux e macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows — PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Os comandos Windows abaixo usam diretamente o Python do ambiente, sem exigir alteração de política de execução do PowerShell.

O `requirements.txt` instala MkDocs 1.6.1 e Material for MkDocs 9.7.7. Use um ambiente exclusivo deste repositório para evitar conflitos com outros projetos.

## 3. Executar localmente

Linux/macOS, com o ambiente ativo:

```bash
python scripts/docs.py serve --dev-addr 127.0.0.1:8000
```

Windows:

```powershell
.\.venv\Scripts\python.exe scripts/docs.py serve --dev-addr 127.0.0.1:8000
```

Abra <http://127.0.0.1:8000/>. O servidor atualiza a página ao salvar arquivos em `docs/`, CSS ou configuração. Para encerrar, pressione `Ctrl+C`.

O script executa o MkDocs na raiz do repositório e silencia somente o banner informativo do Material sobre o futuro MkDocs 2.0. Os avisos reais de validação continuam ativos. Esse comportamento está explicado em comentário no código.

Também é possível usar o comando padrão `python -m mkdocs serve --dev-addr 127.0.0.1:8000`; ele pode exibir o banner do tema.

## 4. Validar e gerar o site

```bash
python scripts/docs.py build --strict
```

No Windows, substitua `python` por `.\.venv\Scripts\python.exe`.

O HTML fica em `site/`, ignorado pelo Git. O modo estrito faz a geração falhar quando encontra avisos de configuração ou links.

## 5. Publicar no GitHub Pages

O workflow `.github/workflows/deploy.yml` instala as dependências com Python 3.12, valida a documentação em modo estrito e publica o conteúdo de `site/` no GitHub Pages a cada push na branch `main`. Também pode ser executado manualmente em **Actions → Deploy MkDocs → Run workflow**.

No repositório do GitHub, selecione **Settings → Pages → Build and deployment → Source → GitHub Actions**. Depois, envie as alterações para `main` e acompanhe a execução na aba **Actions**.

Após o primeiro deploy bem-sucedido, a documentação estará em <https://stagia-startup.github.io/andromeda/>. Não é necessário criar a branch `gh-pages` nem manter o servidor local em execução.

## Estrutura do repositório

```text
andromeda/
├── .github/workflows/deploy.yml # Publicação automática no GitHub Pages
├── docs/
│   ├── index.md                 # Homepage
│   ├── assets/                  # Marca, CSS e fotografias locais
│   ├── requisitos/funcionais/   # RF001–RF122 divididos por módulo
│   ├── arquitetura/            # Componentes, fluxos e decisões
│   ├── infraestrutura/         # VMs, containers, rede e testes
│   └── desenvolvimento/         # Tecnologias e processo
├── scripts/docs.py              # Execução local do MkDocs
├── mkdocs.yml                   # Tema, extensões e navegação
├── requirements.txt             # Dependências fixadas
└── README.md
```

As demais seções de `docs/` cobrem visão geral, módulos, segurança e produto. Comece pela [homepage](docs/index.md), pela [arquitetura de repositórios](docs/desenvolvimento/repositorios.md) ou pelo [laboratório](docs/infraestrutura/laboratorio.md), incluindo o [e-mail sintético coletado pelo GLPI](docs/infraestrutura/email-testes.md).

## Editar o conteúdo

- Escreva em português brasileiro e use links relativos entre páginas.
- Preserve os IDs RF001–RF122, RNF001–RNF018 e RN001–RN010; atualize a matriz ao alterar requisitos.
- Inclua páginas novas na navegação de `mkdocs.yml`.
- Use diagramas e tabelas nas páginas técnicas. Fotografias ficam na homepage e na seção de repositórios.
- Mantenha a atribuição completa junto das imagens e registre fontes em [créditos](docs/desenvolvimento/creditos.md).
- Só marque capacidade como implementada com código, revisão, testes e evidências próprias da startup.

`todo.md`, `requisitos.md` e `orienta.md` foram preservados como fontes de trabalho. As correções posteriores da equipe prevalecem sobre o contexto acadêmico original.

## Problemas comuns

| Sintoma | Como resolver |
|---|---|
| `No module named mkdocs` | Use o Python da `.venv` e instale `requirements.txt` com esse mesmo interpretador |
| `venv` indisponível no Linux | Instale o pacote de suporte a ambientes virtuais da sua distribuição e recrie `.venv` |
| Porta 8000 ocupada | Execute com `--dev-addr 127.0.0.1:8001` e abra a nova porta |
| Diagrama não aparece | Verifique acesso ao runtime Mermaid do tema e o console do navegador; não abra HTML diretamente por `file://` |
| Erro de link no build estrito | Corrija o caminho ou âncora indicada antes de concluir a alteração |

Fotografias, marca e CSS são locais; fontes externas estão desativadas. O runtime dos diagramas Mermaid pode exigir internet. As licenças das fotografias estão documentadas separadamente da licença de código do repositório.

## Referências

- [Instalação do MkDocs](https://www.mkdocs.org/user-guide/installation/)
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
- [Navegação](https://squidfunk.github.io/mkdocs-material/setup/setting-up-navigation/)
- [Diagramas Mermaid](https://squidfunk.github.io/mkdocs-material/reference/diagrams/)
