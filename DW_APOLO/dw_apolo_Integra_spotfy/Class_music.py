class Music:
    def __init__(self,music_id: str,  music_name: str, artist: str, duration: float):
        self.id = music_id
        self.name = music_name
        self.artist = artist
        self.duration = duration
        self.playlists = []

    def add_playlist(self, playlist: list | str):
        self.playlists.append(playlist)

    def get_name(self):
        return self.name

    def get_artist(self):
        return self.artist

    def get_playlists(self):
        return self.playlists

    def get_duration(self):
        return self.duration

    def view_music(self):
        print(f"Nome: {self.name}\nArtist: {self.artist}\nDuracao: {self.duration}\nPlaylists: {self.playlists}")