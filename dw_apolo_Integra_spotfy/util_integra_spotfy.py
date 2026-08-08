import os
import csv
from typing import List, Dict, Any, Optional
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv()
CLIENT_ID: Optional[str] = os.getenv('SPOTIPY_CLIENT_ID')
CLIENT_SECRET: Optional[str] = os.getenv('SPOTIPY_CLIENT_SECRET')
REDIRECT_URI: str = 'http://127.0.0.1:8888/callback'

# Permissões necessárias para ler todas as informações
SCOPE: str = 'user-top-read playlist-modify-private playlist-read-private playlist-read-collaborative'


def autenticar_spotify() -> spotipy.Spotify:
    """Autentica o usuário garantindo renovação automática do token."""
    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError("Senhor, por favor, verifique se SPOTIPY_CLIENT_ID e SPOTIPY_CLIENT_SECRET estão no .env.")

    return spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPE
    ))


def extrair_playlists(sp: spotipy.Spotify) -> List[Dict[str, str]]:
    """Busca todas as playlists do usuário e retorna seus IDs e Nomes para uso como filtro."""
    print("\nMapeando suas playlists para o sistema de filtros, senhor...")

    playlists_estruturadas: List[Dict[str, str]] = []
    playlists_response: Optional[Dict[str, Any]] = sp.current_user_playlists()

    while playlists_response:
        for playlist in playlists_response.get('items', []):
            if not playlist:
                continue

            id_playlist: str = playlist.get('id', '')
            nome_playlist: str = playlist.get('name', 'Desconhecida')

            playlists_estruturadas.append({
                'ID_Playlist': id_playlist,
                'Nome_Playlist': nome_playlist
            })

        # Paginação caso o senhor tenha muitas playlists
        if playlists_response.get('next'):
            playlists_response = sp.next(playlists_response)
        else:
            playlists_response = None

    print(f"Prontinho! Encontrei {len(playlists_estruturadas)} playlists para o senhor.")
    return playlists_estruturadas

def extrair_todas_musicas_playlists(sp: spotipy.Spotify) -> List[Dict[str, str]]:
    """Busca todas as playlists e extrai ID, Nome, Ano, Artista e ID da Playlist de cada música."""
    print("\nIniciando a varredura de todas as suas playlists, senhor. Isso pode levar alguns segundos...")

    dados_estruturados: List[Dict[str, str]] = []

    # Busca a primeira página de playlists
    playlists_response: Optional[Dict[str, Any]] = sp.current_user_playlists()

    while playlists_response:
        for playlist in playlists_response.get('items', []):
            if not playlist:
                continue

            id_playlist: str = playlist.get('id', '')
            nome_playlist: str = playlist.get('name', 'Desconhecida')

            print(f"Mapeando músicas da playlist: {nome_playlist}")

            # Busca as músicas da playlist atual (lida com paginação interna)
            musicas_response: Optional[Dict[str, Any]] = sp.playlist_items(id_playlist, additional_types=('track',))

            while musicas_response:
                for item in musicas_response.get('items', []):
                    track: Optional[Dict[str, Any]] = item.get('track')

                    # Ignora itens inválidos ou episódios de podcast
                    if not track or track.get('type') != 'track':
                        continue

                    id_musica: str = track.get('id') or 'ID_Local/Indisponível'
                    nome_musica: str = track.get('name', 'N/A')

                    # Extração e formatação dos artistas
                    artistas_lista: List[str] = [artista.get('name', '') for artista in track.get('artists', [])]
                    artistas: str = ", ".join(artistas_lista)

                    # Extração do ano de lançamento
                    album: Dict[str, Any] = track.get('album', {})
                    data_lancamento: str = album.get('release_date', '')
                    ano: str = data_lancamento.split('-')[0] if data_lancamento else 'N/A'

                    # Adicionando o registro formatado exatamente como o senhor pediu
                    dados_estruturados.append({
                        'ID_Musica': id_musica,
                        'Nome_Musica': nome_musica,
                        'Ano': ano,
                        'Artista': artistas,
                        'ID_Playlist': id_playlist
                    })

                # Paginação das músicas (caso a playlist tenha mais de 100 faixas)
                if musicas_response.get('next'):
                    musicas_response = sp.next(musicas_response)
                else:
                    musicas_response = None

        # Paginação das playlists (caso o senhor tenha mais de 50)
        if playlists_response.get('next'):
            playlists_response = sp.next(playlists_response)
        else:
            playlists_response = None

    return dados_estruturados

def gerar_csv(dados: List[Dict[str, str]], nome_arquivo: str = 'minhas_musicas_spotify.csv') -> None:
    """Exporta a estrutura de dados perfeitamente mapeada para CSV."""
    if not dados:
        print("Nenhuma música foi encontrada para exportação, senhor.")
        return

    colunas: List[str] = ['ID_Musica', 'Nome_Musica', 'Ano', 'Artista', 'ID_Playlist']

    with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
        writer: csv.DictWriter = csv.DictWriter(arquivo, fieldnames=colunas)
        writer.writeheader()
        writer.writerows(dados)

    print(
        f"\nMissão cumprida! O arquivo '{nome_arquivo}' foi gerado com sucesso contendo {len(dados)} faixas. Está prontinho para o senhor analisar.")