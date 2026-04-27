"""Gera uma representação em texto da estrutura de pastas a partir de um caminho raiz.

Raises:
    FileNotFoundError: Se o caminho raiz não existir.
    NotADirectoryError: Se o caminho informado não for uma pasta.

Returns:
    list[str]: A lista de linhas que representam a árvore de diretórios.
"""
from pathlib import Path
import argparse


def deve_ignorar(item: Path, ignorar: set[str]) -> bool:
    """Verifica se um item deve ser ignorado.

    Args:
        item (Path): O item a ser verificado.
        ignorar (set[str]): O conjunto de nomes de arquivos ou pastas a serem ignorados.

    Returns:
        bool: True se o item deve ser ignorado, False caso contrário.
    """
    return item.name in ignorar


def extensao_permitida(item: Path, extensoes: set[str] | None) -> bool:
    """Verifica se a extensão de um item é permitida.

    Args:
        item (Path): O item a ser verificado.
        extensoes (set[str] | None): O conjunto de extensões permitidas.

    Returns:
        bool: True se a extensão for permitida, False caso contrário.
    """
    if item.is_dir():
        return True

    if not extensoes:
        return True

    return item.suffix.lower() in extensoes


def gerar_arvore(
    caminho: Path,
    prefixo: str = "",
    nivel: int = 0,
    max_nivel: int | None = None,
    ignorar: set[str] | None = None,
    extensoes: set[str] | None = None,
) -> list[str]:
    """Gera uma representação em texto da estrutura de pastas.

    Args:
        caminho (Path): Caminho do diretório a ser processado.
        prefixo (str, optional): Prefixo para indentação. Defaults to "".
        nivel (int, optional): Nível de profundidade. Defaults to 0.
        max_nivel (int | None, optional): Profundidade máxima. Defaults to None.
        ignorar (set[str] | None, optional): Conjunto de nomes a serem ignorados. Defaults to None.
        extensoes (set[str] | None, optional): Conjunto de extensões permitidas. Defaults to None.

    Returns:
        list[str]: A lista de linhas que representam a árvore de diretórios.
    """
    ignorar = ignorar or set()
    linhas = []

    if max_nivel is not None and nivel >= max_nivel:
        return linhas

    itens = [
        item
        for item in caminho.iterdir()
        if not deve_ignorar(item, ignorar)
        and extensao_permitida(item, extensoes)
    ]

    itens = sorted(itens, key=lambda x: (x.is_file(), x.name.lower()))

    for i, item in enumerate(itens):
        is_last = i == len(itens) - 1
        conector = "└─ " if is_last else "├─ "

        nome = item.name + "/" if item.is_dir() else item.name
        linhas.append(prefixo + conector + nome)

        if item.is_dir():
            novo_prefixo = prefixo + ("   " if is_last else "│  ")
            linhas.extend(
                gerar_arvore(
                    item,
                    prefixo=novo_prefixo,
                    nivel=nivel + 1,
                    max_nivel=max_nivel,
                    ignorar=ignorar,
                    extensoes=extensoes,
                )
            )

    return linhas


def normalizar_extensoes(extensoes: list[str] | None) -> set[str] | None:
    """Normaliza a lista de extensões, garantindo que todas comecem\
        com ponto e estejam em minúsculas.

    Args:
        extensoes (list[str] | None): lista de extensões fornecida pelo usuário.

    Returns:
        set[str] | None: conjunto de extensões normalizadas (com ponto e em minúsculas)\
            ou None se a lista for vazia.
    """
    if not extensoes:
        return None

    return {
        ext.lower() if ext.startswith(".") else f".{ext.lower()}"
        for ext in extensoes
    }


def main():
    """Função principal que processa os argumentos da linha de comando\
        e gera a árvore de diretórios.

    Raises:
        FileNotFoundError: Se o caminho raiz não existir.
        NotADirectoryError: Se o caminho informado não for uma pasta.
    """
    parser = argparse.ArgumentParser(
        description="Lista o conteúdo de uma pasta em formato de árvore."
    )

    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Caminho da pasta raiz. Default: pasta atual."
    )

    parser.add_argument(
        "-i",
        "--ignore",
        nargs="*",
        default=[],
        help="Arquivos ou pastas para ignorar. Ex: --ignore .git __pycache__ .venv"
    )

    parser.add_argument(
        "-d",
        "--depth",
        type=int,
        default=None,
        help="Profundidade máxima da árvore. Ex: --depth 3"
    )

    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Arquivo .txt para salvar o resultado. Ex: --output estrutura.txt"
    )

    parser.add_argument(
        "-e",
        "--extensions",
        nargs="*",
        default=None,
        help="Extensões permitidas. Ex: --extensions py txt json"
    )

    args = parser.parse_args()

    raiz = Path(args.path).resolve()

    if not raiz.exists():
        raise FileNotFoundError(f"Caminho não encontrado: {raiz}")

    if not raiz.is_dir():
        raise NotADirectoryError(f"O caminho informado não é uma pasta: {raiz}")

    ignorar = set(args.ignore)
    extensoes = normalizar_extensoes(args.extensions)

    linhas = [raiz.name + "/"]
    linhas.extend(
        gerar_arvore(
            raiz,
            max_nivel=args.depth,
            ignorar=ignorar,
            extensoes=extensoes,
        )
    )

    resultado = "\n".join(linhas)

    if args.output:
        output_path = Path(args.output)
        output_path.write_text(resultado, encoding="utf-8")
        print(f"Arquivo salvo em: {output_path.resolve()}")
    else:
        print(resultado)


if __name__ == "__main__":
    main()
