import json
import os
from mutagen.mp3 import MP3
from pathlib import Path
from mutagen.id3 import ID3
from functools import wraps
import pandas as pd
import time
from pandas.core.interchange.dataframe_protocol import DataFrame


def timer_exec(func):
    @wraps(func)
    def warpper(*args, **kwargs):
        inicio = time.perf_counter()
        print("Executando...")
        result = func(*args, **kwargs)
        fim = time.perf_counter()
        tempo_total = round(fim - inicio, 2)
        if tempo_total >= 60:
            tempo_total /= 60
            print(f'✨ Tempo de execucao: {tempo_total}m')
        else:
            print(f'✨ Tempo de execucao: {tempo_total}s')
        return result
    return warpper


def data_frame(list_linhas):
    df = pd.DataFrame(list_linhas)
    df['Ano'] = df['Ano'].astype('str')
    df['Artista'] = df['Artista'].astype('str')
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_rows', 20)
    return df


def escrita_txt(playlist_name: str, music_list: list, caminho_arquivo: Path):
    with open(caminho_arquivo, 'a', encoding='utf-8') as arq:
        arq.write(str(playlist_name) + '\n')
        for music in music_list:
            arq.write('\t' + music + '\n')
        arq.write(f'quant:{len(music_list)}\n')
        arq.write('-' * 20 + '\n')


def extracao_dados(caminho:Path, limit_flag=None) -> list | str:
    try:
        dic_musics = []
        limit = 0
        for arquivo in caminho.rglob('*.mp3'):
            infos_music = MP3(arquivo)
            tags = ID3(arquivo)
            playlist_name = arquivo.parent.name
            music_name = arquivo.name.replace(".mp3", "")
            music_duracao = round(infos_music.info.length / 60, 2)
            music_artista = tags.get('TPE1')
            music_ano = tags.get('TDRC')
            dic_musics.append({"Playlist":playlist_name, "Nome": music_name, "Artista":music_artista, "Ano":music_ano, "Duracao":music_duracao})
            if limit_flag is not None:
                limit += 1
                if limit > 50:
                    break
        return dic_musics
    except Exception as e:
        return f'Erro na funcao (doc_music): {e}'


def export_to_txt(dataf: DataFrame, caminho_arq:str):
    caminho_arq = Path(caminho_arq + '/doc_music.txt')
    if caminho_arq.is_file():
        os.remove(caminho_arq)
    playlists = dataf['Playlist'].unique().tolist()
    playlists.sort()
    for playlist in playlists:
        musicas = dataf[dataf['Playlist'] == playlist]['Nome'].tolist()
        musicas.sort()
        escrita_txt(playlist, musicas, caminho_arq)


@timer_exec
def main(caminho_input: str, caminho_output: str, formato_expor: str, limit_flag=None):
    caminho_input = Path(caminho_input)
    dic = extracao_dados(caminho_input, limit_flag)
    dataf = data_frame(dic)
    if formato_expor == 'txt':
        export_to_txt(dataf, caminho_output)
    elif formato_expor == 'csv':
        caminho_output = Path(caminho_output + '/doc_music.csv')
        dataf.to_csv(caminho_output, index=False)

def macth_music(caminho_doc: str, caminho_dados_exportados: str):
    caminho_doc = Path(caminho_doc)
    caminho_dados_export = Path(caminho_dados_exportados)
    with open(caminho_dados_export, 'r', encoding='utf-8') as arq:
        dados = json.load(arq)
        for playlist in dados['playlists']:
            nome_playlist = playlist['name']
            nome_music = playlist['items'][0]
            print(nome_playlist)
            print(nome_music)
    pass


if __name__ == '__main__':
    caminho_input = "G:/Meu Drive/05_Arquivos/Audios/Music"
    caminho_output = "C:/Users/CintraMan/Downloads"
    caminho_dados_exportados = "C:/Users/CintraMan/Downloads/Compressed/my_spotify_data/Spotify Account Data/Playlist1.json"
    #main(caminho_input, caminho_output, 'csv')
    macth_music(caminho_output, caminho_dados_exportados)


    #caminho_input = Path(caminho_input)

    #dic = extracao_dados(caminho_input, limit_flag=True)
    #df = data_frame(dic)
    #export_to_txt(df)
    #export_to_txt(df)
    #print(df.info())
    pass