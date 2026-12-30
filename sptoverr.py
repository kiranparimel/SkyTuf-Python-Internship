# Create a MusicPlayer Class and Subclass Spotify to Override Play Method
    class MusicPlayer:
    def play(self):
        print("Playing music")

class Spotify(MusicPlayer):
    def play(self):
        print("Playing music on Spotify")

m = MusicPlayer()
s = Spotify()

m.play()
s.play()