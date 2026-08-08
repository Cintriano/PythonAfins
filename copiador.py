import os
import re
import shutil


def extrair_nomes_limpos(caminho_txt):
    """Lê o TXT e extrai apenas o identificador/nome do arquivo (ex: VID_11437)."""
    nomes = set()
    # Expressão regular para capturar o padrão depois dos colchetes [xx:xx]
    padrao = re.compile(r"\[\d{2}:\d{2}\]\s*(.+)")

    with open(caminho_txt, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            match = padrao.search(linha)
            if match:
                nome_limpo = match.group(1).strip()
                if nome_limpo:
                    nomes.add(nome_limpo)
            elif linha and not linha.startswith("["):
                # Caso a linha já esteja sem o prefixo de tempo
                nomes.add(linha)

    return nomes


def copiar_arquivos_recursivo():
    caminho_txt = input("Caminho do arquivo TXT: ").strip('"\'')
    pasta_origem = input("Diretório de ORIGEM: ").strip('"\'')
    pasta_destino = input("Diretório de DESTINO: ").strip('"\'')

    if not os.path.isfile(caminho_txt):
        print("\n❌ Arquivo TXT não encontrado.")
        return

    if not os.path.exists(pasta_origem):
        print("\n❌ Pasta de origem não encontrada.")
        return

    # Cria o destino se não existir
    os.makedirs(pasta_destino, exist_ok=True)

    # Extrai os alvos do TXT
    alvos = extrair_nomes_limpos(caminho_txt)
    print(f"\n📋 {len(alvos)} nomes identificados no TXT.")

    encontrados = set()
    copiados = 0

    print("\n🔍 Iniciando varredura recursiva...")

    # Mapeamento recursivo da pasta de origem
    for raiz, _, arquivos in os.walk(pasta_origem):
        for arquivo in arquivos:
            nome_sem_ext, _ = os.path.splitext(arquivo)

            # Verifica se o arquivo atual bate com algum nome da lista
            for alvo in alvos:
                if alvo in (arquivo, nome_sem_ext):
                    caminho_origem_completo = os.path.join(raiz, arquivo)
                    caminho_destino_completo = os.path.join(
                        pasta_destino, arquivo
                    )

                    print(f"➜ Copiando: {arquivo}")
                    shutil.copy2(caminho_origem_completo, caminho_destino_completo)

                    encontrados.add(alvo)
                    copiados += 1

    # Resumo final
    print("\n" + "=" * 40)
    print(f"✅ Concluído! {copiados} arquivo(s) copiado(s).")

    nao_encontrados = alvos - encontrados
    if nao_encontrados:
        print(f"\n⚠️ {len(nao_encontrados)} arquivo(s) não encontrado(s):")
        for item in nao_encontrados:
            print(f" - {item}")


if __name__ == "__main__":
    copiar_arquivos_recursivo()