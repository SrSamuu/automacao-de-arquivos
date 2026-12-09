"""Organiza os arquivos de uma pasta por tipo.

Cria uma pasta pra cada tipo (Imagens, Documentos, Planilhas...)
e move os arquivos pra dentro. Nada é apagado, só movido.

Uso:
    python3 organizador.py ~/Downloads --dry-run
    python3 organizador.py ~/Downloads
    python3 organizador.py ~/Downloads --relatorio relatorio.txt
"""

import argparse
import shutil
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

# Extensão -> pasta de destino
CATEGORIAS = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg"},
    "Documentos": {".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf"},
    "Planilhas": {".xls", ".xlsx", ".csv", ".ods"},
    "Apresentacoes": {".ppt", ".pptx", ".odp"},
    "Midia": {".mp3", ".wav", ".mp4", ".avi", ".mkv", ".mov"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Programas": {".exe", ".msi", ".deb", ".apk"},
}


def categoria_de(arquivo):
    """Devolve a pasta certa pra extensão do arquivo, ou 'Outros'."""
    for nome, extensoes in CATEGORIAS.items():
        if arquivo.suffix.lower() in extensoes:
            return nome
    return "Outros"


def destino_livre(caminho):
    """Se já existe um arquivo com esse nome, acrescenta (1), (2)..."""
    if not caminho.exists():
        return caminho
    numero = 1
    while True:
        novo = caminho.with_name(f"{caminho.stem} ({numero}){caminho.suffix}")
        if not novo.exists():
            return novo
        numero += 1


def organizar(pasta, simular, relatorio=None):
    """Organiza os arquivos da pasta. Devolve a contagem por categoria."""
    if not pasta.is_dir():
        print(f"Não achei essa pasta: {pasta}")
        sys.exit(1)

    arquivos = [a for a in pasta.iterdir() if a.is_file()]
    # Não mexe no próprio relatório, se ele estiver na mesma pasta.
    if relatorio is not None:
        arquivos = [a for a in arquivos if a.resolve() != relatorio.resolve()]

    contagem = Counter()
    linhas = [f"Organização de {pasta} — {datetime.now():%Y-%m-%d %H:%M}"]

    for arquivo in sorted(arquivos):
        categoria = categoria_de(arquivo)
        destino = destino_livre(pasta / categoria / arquivo.name)
        contagem[categoria] += 1
        acao = "moveria" if simular else "movido"
        print(f"{arquivo.name} -> {categoria}/ ({acao})")
        linhas.append(f"{arquivo.name} -> {categoria}/{destino.name}")
        if not simular:
            destino.parent.mkdir(exist_ok=True)
            shutil.move(str(arquivo), str(destino))

    linhas.append("")
    linhas.append("Resumo:")
    for categoria, total in sorted(contagem.items()):
        linhas.append(f"  {categoria}: {total}")

    if relatorio is not None:
        relatorio.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        print(f"Relatório salvo em {relatorio}")

    print(f"\nTotal: {sum(contagem.values())} arquivo(s).")
    for categoria, total in sorted(contagem.items()):
        print(f"  {categoria}: {total}")
    return contagem


def main():
    parser = argparse.ArgumentParser(
        description="Organiza os arquivos de uma pasta por tipo."
    )
    parser.add_argument("pasta", help="pasta a organizar, ex.: ~/Downloads")
    parser.add_argument("--dry-run", action="store_true",
                        help="só mostra o que faria, sem mover nada")
    parser.add_argument("--relatorio", help="salva um relatório em arquivo txt")
    args = parser.parse_args()

    pasta = Path(args.pasta).expanduser()
    relatorio = Path(args.relatorio).expanduser() if args.relatorio else None
    if args.dry_run:
        print("Modo simulação — nada vai ser movido.")
    organizar(pasta, args.dry_run, relatorio)


if __name__ == "__main__":
    main()
