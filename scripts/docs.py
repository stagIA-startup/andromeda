"""Executa o MkDocs com as configurações locais da documentação."""

import os
from pathlib import Path

# O Material 9.7.7 exibe um aviso informativo sobre o futuro MkDocs 2.0.
# Este projeto fixa MkDocs 1.6.1: suprimir somente esse banner, mantendo
# os avisos de links, configuração e build, inclusive no modo estrito.
os.environ["NO_MKDOCS_2_WARNING"] = "true"

from mkdocs.__main__ import cli


if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parents[1])
    cli()
