from util_integra_spotfy import autenticar_spotify, gerar_csv, extrair_todas_musicas_playlists, extrair_playlists
from Class_playlist import Playlist
from Class_music import Music

def main():
    sp = autenticar_spotify()
    playlists = extrair_playlists(sp)
    #musicas = extrair_todas_musicas_playlists(sp)
    playlist_list: list[Playlist] = []
    for play in playlists:
        playlist_list.append(Playlist(play["ID_Playlist"], play["Nome_Playlist"]))
    for play in playlist_list:
        play.view_playlist()

    #gerar_csv()
    ids= ["2IcLDdxzHZJWeLx14mdWkm", "6CJLqDrU6dprNIRgD7qSOO", "0X0SPNNV8Dsz0gjWi2Pj3s", "0C9BienAtZMpWImZgZfnf1"]

if __name__=="__main__":
    main()