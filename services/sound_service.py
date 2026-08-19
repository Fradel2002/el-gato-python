from pygame import mixer

class SoundService:
    def __init__(self, path: str | None = None):
        mixer.init()
        self.path = path

    def play(self, sound_name):
        sound = mixer.Sound(f"{self.path}{sound_name}.mp3")
        sound.play()

    def init_game(self, music_name):
        mixer.music.load(f"{self.path}{music_name}.mp3")
        mixer.music.set_volume(0.7)
        mixer.music.play(-1)

    def stop_music(self):
        mixer.music.stop()
