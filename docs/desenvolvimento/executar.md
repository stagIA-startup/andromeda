# Executar a documentação localmente

Este repositório serve o portal MkDocs; os serviços da plataforma não são iniciados por esse comando. Use Python 3.11 ou superior e instale as dependências em ambiente próprio.

=== "Linux e macOS"

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python scripts/docs.py serve --dev-addr 127.0.0.1:8000
    ```

=== "Windows — PowerShell"

    ```powershell
    py -3 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe scripts/docs.py serve --dev-addr 127.0.0.1:8000
    ```

Abra <http://127.0.0.1:8000/> e encerre com `Ctrl+C`. Se a porta estiver ocupada, troque por `8001`. Alterações salvas recarregam a documentação.

## Validar antes de entregar

```bash
python scripts/docs.py build --strict
```

No Windows, use `.\.venv\Scripts\python.exe` no lugar de `python`. A saída vai para `site/`, ignorado pelo Git. Não há publicação configurada.

## Dependências e convenções

`requirements.txt` fixa MkDocs e Material. O script `scripts/docs.py` silencia somente o banner informativo do tema sobre MkDocs 2.0, preservando erros e avisos reais. Fotografias, CSS e marca são locais; Mermaid pode precisar de internet para carregar seu runtime.

As páginas ficam em `docs/` e a navegação em `mkdocs.yml`. Adicione fotografias somente à homepage ou à arquitetura de repositórios, com atribuição visível. Nas demais páginas, priorize tabelas, diagramas e exemplos de código.
