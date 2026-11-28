class Playlist:
    def __init__(self, playlist_id: str, playlist_name: str):
        self.id = playlist_id
        self.name = playlist_name
        self.musics = []

    def add_musics(self, musics: list | str):
        self.musics.append(musics)

    def get_name(self):
        return self.name

    def get_musics(self):
        return self.musics

    def view_playlist(self):
        print(f"ID: {self.id}\nNome: {self.name}\nMusics: {self.musics}")