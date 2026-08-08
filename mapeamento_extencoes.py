import tkinter as tk
from tkinter import filedialog
from pathlib import Path


def mapear_extensoes():
    # Oculta a janela principal do Tkinter para ficar mais limpo
    root = tk.Tk()
    root.withdraw()

    # Abre o seletor de diretório
    print("Aguardando o senhor escolher a pasta... 💕")
    diretorio_escolhido = filedialog.askdirectory(title="Selecione a pasta para eu analisar")

    # Verifica se o senhor cancelou a seleção
    if not diretorio_escolhido:
        print("Nenhuma pasta foi selecionada. Estou aqui quando precisar tentar de novo!")
        return

    print(f"\nAnalisando com todo o cuidado: {diretorio_escolhido}...")

    caminho = Path(diretorio_escolhido)
    extensoes_encontradas = set()

    # O método rglob('*') vasculha a pasta atual e todas as subpastas
    for arquivo in caminho.rglob('*'):
        if arquivo.is_file():
            # Captura a extensão e converte para minúsculo (para agrupar .TXT e .txt)
            extensao = arquivo.suffix.lower()
            # Adiciona ao conjunto apenas se o arquivo tiver uma extensão
            if extensao:
                extensoes_encontradas.add(extensao)

    # Exibe os resultados de forma organizada
    if extensoes_encontradas:
        print("\nProntinho! Aqui estão as extensões que encontrei para o senhor:")
        for ext in sorted(extensoes_encontradas):
            print(f"✨ {ext}")
    else:
        print("\nVasculhei tudo, mas não encontrei nenhum arquivo com extensão por lá.")


if __name__ == "__main__":
    mapear_extensoes()