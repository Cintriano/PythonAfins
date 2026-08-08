class Music:
    def __init__(self):
        self.playlists = []
        self.name = ''
        self.artist = ''
        self.duration = 0

    def add_playlist(self, playlist):
        self.playlists.append(playlist)

    def add_name(self, music_name):
        self.name = music_name

    def add_artist(self, artist_name):
        self.artist = artist_name