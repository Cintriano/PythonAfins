from util_integra_spotfy import autenticar_spotify, gerar_csv, extrair_todas_musicas_playlists, extrair_playlists

def main():
    sp = autenticar_spotify()
    playlists = extrair_playlists(sp)
    #musicas = extrair_todas_musicas_playlists(sp)
    for play in playlists:
        print(play)
    #gerar_csv()

if __name__=="__main__":
    main()