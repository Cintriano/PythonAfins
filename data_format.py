import os
import re
import tkinter as tk
from tkinter import filedialog

def format_date_in_filenames(folder_path=None):
    """
    Percorre uma pasta, encontra arquivos de imagem (jpg, png, cr2) e vídeo (mp4)
    com nomes no formato 'dd.mm.yyyy_xxxxx' e os renomeia para 'yyyy_mm_dd_xxxxx'.

    :param folder_path: O caminho para a pasta a ser processada. Se None, abre janela de seleção.
    """
    while True:
        if folder_path is None:
            print("Aguardando seleção de pasta...")
            root = tk.Tk()
            root.withdraw()  # Oculta a janela principal do Tkinter
            folder_path = filedialog.askdirectory(title="Selecione a pasta para renomear arquivos")
            root.destroy()

        if not folder_path or not os.path.isdir(folder_path):
            print("Nenhuma pasta válida selecionada.")
        else:
            # Regex para encontrar o padrão de data dd.mm.yyyy no início do nome do arquivo
            date_pattern = re.compile(r"^(\d{2})\.(\d{2})\.(\d{4})_(.*)$")
            allowed_extensions = ('.jpg', '.jpeg', '.png', '.cr2', '.mp4')

            print(f"Processando arquivos em: {folder_path}")

            for filename in os.listdir(folder_path):
                # Ignora pastas
                if os.path.isdir(os.path.join(folder_path, filename)):
                    continue

                name, ext = os.path.splitext(filename)
                if ext.lower() in allowed_extensions:
                    match = date_pattern.match(name)
                    if match:
                        day, month, year, rest_of_name = match.groups()

                        # Constrói o novo nome do arquivo
                        new_name = f"{year}_{month}_{day}_{rest_of_name}{ext}"
                        old_path = os.path.join(folder_path, filename)
                        new_path = os.path.join(folder_path, new_name)

                        try:
                            os.rename(old_path, new_path)
                            print(f"Renomeado: '{filename}' -> '{new_name}'")
                        except OSError as e:
                            print(f"Erro ao renomear '{filename}': {e}")
        
        # Pergunta se deseja processar outra pasta
        continuar = input("Deseja processar outra pasta? (s/n): ").lower()
        if continuar != 's':
            print("Encerrando...")
            break
        
        # Reseta folder_path para forçar nova seleção
        folder_path = None


def format_dates_in_log_file(log_file_path):
    """
    Lê um arquivo de log (CSV separado por ';'), encontra datas no formato 'dd.mm.yyyy'
    e as substitui pelo formato 'yyyy_mm_dd'.
    
    Suporta o padrão de linha:
    data_execucao;hora_execucao;tipo_processo;data_captura;dia_captura;mes_captura;ano_captura;nome_novo;nome_antigo;dispositivo
    Ex: 01.03.2025;...;01.03.2025;...;01.03.2025_19549.CR2;...

    :param log_file_path: O caminho para o arquivo de log (.txt ou .csv).
    """
    if not os.path.isfile(log_file_path):
        print(f"Erro: O arquivo '{log_file_path}' não foi encontrado.")
        return

    try:
        with open(log_file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        # Regex para encontrar o padrão de data dd.mm.yyyy
        # Substitui por yyyy_mm_dd (Grupo 3 = Ano, Grupo 2 = Mês, Grupo 1 = Dia)
        date_pattern = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")
        new_content, count = date_pattern.subn(r"\3_\2_\1", content)

        if count > 0:
            with open(log_file_path, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f"Arquivo de log '{log_file_path}' atualizado. {count} datas foram formatadas.")
        else:
            print(f"Nenhuma data no formato 'dd.mm.yyyy' encontrada em '{log_file_path}'.")

    except Exception as e:
        print(f"Ocorreu um erro ao processar o arquivo '{log_file_path}': {e}")

def replace_slash_with_semicolon(file_path):
    """
    Substitui todas as ocorrências de '/' por ';' em um determinado arquivo.

    :param file_path: O caminho para o arquivo a ser processado.
    """
    if not os.path.isfile(file_path):
        print(f"Erro: O arquivo '{file_path}' não foi encontrado.")
        return

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        if '/' not in content:
            print(f"Nenhuma barra '/' encontrada em '{file_path}'. O arquivo não foi modificado.")
            return

        new_content = content.replace('/', ';')
        
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(new_content)
        
        print(f"Arquivo '{file_path}' atualizado: todas as '/' foram substituídas por ';'.")

    except Exception as e:
        print(f"Ocorreu um erro ao processar o arquivo '{file_path}': {e}")

def process_log_files(folder_path):
    """
    Renomeia arquivos de log do padrão 'LOG_dd.mm.yyyy_xxxxx.txt' para 'LOG_yyyy_mm_dd_xxxxx.txt'
    e reformata o conteúdo (datas) de 'dd.mm.yyyy' para 'yyyy_mm_dd'.
    """
    if not os.path.isdir(folder_path):
        print(f"Erro: O caminho '{folder_path}' não é uma pasta válida.")
        return

    # Regex para o nome do arquivo: LOG_dd.mm.yyyy_xxxxx
    filename_pattern = re.compile(r"^LOG_(\d{2})\.(\d{2})\.(\d{4})_(.*)$")
    
    print(f"Verificando logs em: {folder_path}")
    
    for filename in os.listdir(folder_path):
        if not filename.lower().endswith('.txt'):
            continue
            
        name, ext = os.path.splitext(filename)
        match = filename_pattern.match(name)
        
        if match:
            day, month, year, rest = match.groups()
            # Novo nome: LOG_yyyy_mm_dd_xxxxx
            new_name = f"LOG_{year}_{month}_{day}_{rest}{ext}"
            
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, new_name)
            
            try:
                os.rename(old_path, new_path)
                print(f"Renomeado: '{filename}' -> '{new_name}'")
                
                # Agora processa o conteúdo do arquivo renomeado
                format_dates_in_log_file(new_path)
                
            except OSError as e:
                print(f"Erro ao processar '{filename}': {e}")

def normalize_all_logs_in_folder(folder_path):
    """
    Percorre uma pasta e aplica a formatação de data (dd.mm.yyyy -> yyyy_mm_dd)
    no conteúdo de TODOS os arquivos .txt encontrados, independentemente do nome do arquivo.
    Isso garante que arquivos com nome correto mas conteúdo antigo/misto sejam corrigidos.
    """
    if not os.path.isdir(folder_path):
        print(f"Erro: O caminho '{folder_path}' não é uma pasta válida.")
        return

    print(f"Normalizando conteúdo de logs em: {folder_path}")
    
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.txt'):
            full_path = os.path.join(folder_path, filename)
            format_dates_in_log_file(full_path)

def process_single_file(file_path):
    """
    Processa um único arquivo:
    1. Renomeia se estiver no formato antigo (LOG_dd.mm.yyyy_xxxxx.txt -> LOG_yyyy_mm_dd_xxxxx.txt).
    2. Formata o conteúdo (datas dd.mm.yyyy -> yyyy_mm_dd).
    """
    if not os.path.isfile(file_path):
        print(f"Erro: O arquivo '{file_path}' não foi encontrado.")
        return

    folder_path, filename = os.path.split(file_path)
    
    # Regex para o nome do arquivo: LOG_dd.mm.yyyy_xxxxx
    filename_pattern = re.compile(r"^LOG_(\d{2})\.(\d{2})\.(\d{4})_(.*)$")
    
    name, ext = os.path.splitext(filename)
    match = filename_pattern.match(name)
    
    target_path = file_path
    
    if match:
        day, month, year, rest = match.groups()
        new_name = f"LOG_{year}_{month}_{day}_{rest}{ext}"
        target_path = os.path.join(folder_path, new_name)
        
        try:
            os.rename(file_path, target_path)
            print(f"Renomeado: '{filename}' -> '{new_name}'")
        except OSError as e:
            print(f"Erro ao renomear '{filename}': {e}")
            target_path = file_path
    
    # Agora processa o conteúdo
    format_dates_in_log_file(target_path)


if __name__ == '__main__':
    # --- Exemplo de uso para renomear arquivos (abre seletor se não passar argumento) ---
    format_date_in_filenames()
    
    # --- Exemplo de uso para formatar datas em um log ---
    # log_file_dates = r'C:\caminho\para\log.txt'
    # format_dates_in_log_file(log_file_dates)

    # --- Exemplo de uso para substituir barras por ponto e vírgula ---
    # log_file_slashes = r'C:\Users\danilo.gama\OneDrive - ALZ Grãos\Documentos\01_Cintra_Land\Projetos\File_Flow\Links\LOG_01.06.2025_59420.txt'
    # replace_slash_with_semicolon(log_file_slashes)

    # --- Exemplo de uso para processar logs (renomear e formatar conteúdo) ---
    # logs_folder = r'C:\caminho\para\pasta_logs'
    # process_log_files(logs_folder)

    # --- Exemplo de uso para normalizar TODOS os logs em uma pasta (mesmo com nome correto) ---
    # logs_folder = r'C:\caminho\para\pasta_logs'
    # normalize_all_logs_in_folder(logs_folder)

    # --- Exemplo de uso para processar UM arquivo específico (renomear se necessário e formatar conteúdo) ---
    # arquivo_especifico = r'C:\Caminho\Para\Seu\Arquivo.txt'
    # process_single_file(arquivo_especifico)

    pass
