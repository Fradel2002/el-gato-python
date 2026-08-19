from tkinter import Tk
from services.sound_service import SoundService

class Settings:
    def __init__(self, root: Tk, path):
        self.root = root
        self.sounds_service = SoundService(f"{path}assets/sounds/")
        self.name_app = "JUEGO DEL GATO"
        self._path = path
        self.mode = "Light"
        self.config_game = {
            "sound": True,
        }

        # Configuración predeterminada
        self.root.config(bg=self.get_color("bg"))
        self.is_music = True
        self.is_open_toplevel = False

    # Sonidos y efectos
    def play(self, sound_name):
        self.sounds_service.play(sound_name)
    def init_game(self, music_name):
        self.sounds_service.init_game(music_name)
        self.is_music = True
    def stop_music(self):
        self.sounds_service.stop_music()
        self.is_music = False

    def get_path(self):
        return self._path

    def get_title(self):
        return self.name_app

    def set_title(self, title):
        self.root.title(f"{self.get_title()} | {title}")

    def get_color(self, name_color: str) -> str:
        """
            Obtener el color para widget en espécifico. Podrá usar estas variantes:\n
            bg: Blanco - Background \n
            c0: Blanco \n
            c1: Negro \n
            c2: Morado \n
            c3: Gris \n
            c4: Rojo \n
            c5: Verde \n
            c6: Azul
        """
        colors = {
            "bg": "#F8FAFC" if self.mode == "Light" else "#F8FAFC",  # Blanco - Background
            "c0": "#F8FAFC" if self.mode == "Light" else "#F8FAFC",  # Blanco
            "c1": "#000000" if self.mode == "Light" else "#000000",  # Negro
            "c2": "#7B61FF" if self.mode == "Light" else "#7B61FF",  # Morado
            "c3": "#989898" if self.mode == "Light" else "#989898",  # Gris
            "c4": "#EF4444" if self.mode == "Light" else "#EF4444",  # Rojo
            "c5": "#4ADE80" if self.mode == "Light" else "#4ADE80",  # Verde
            "c6": "#2563EB" if self.mode == "Light" else "#2563EB",  # Azul
        }

        if name_color in colors:
            return colors[name_color]
        return colors['bg']

    @staticmethod
    def get_font(name_font: str) -> tuple:
        fonts = {
            "title": ('Segoe UI', 18, 'bold'),
            "subtitle": ('Segoe UI', 11, 'bold'),
            "body": ('Segoe UI', 10, 'normal'),
            "button": ('Segoe UI', 10, 'bold'),
            "button_board": ('Segoe UI', 30, 'bold'),
        }

        if name_font in fonts:
            return fonts[name_font]

        return fonts['title']

    @staticmethod
    def center_window(window, width, height):
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()

        x = (screen_width - width) // 2
        y = (screen_height - height) // 2

        window.geometry(f"{width}x{height}+{x}+{y}")

    def set_geometry(self, geometry: str):
        x, y = geometry.split("x")

        self.root.geometry(geometry)
        self.root.minsize(int(x), int(y))

        self.center_window(self.root, int(x), int(y))
