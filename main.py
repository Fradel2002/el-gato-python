from tkinter import Tk
from controllers.board_controller import BoardController
from controllers.player_controller import PlayerController
from core.db import DataBase
from settings.settings import Settings
from views.dashboard import Dashboard
from views.login import Login
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Application(Tk):
    """Clase que ejecutará el juego "El Gato"."""
    def __init__(self, *args, **kwargs):
        # Inicialización de la herencia (Tkinter)
        super().__init__(*args, **kwargs)

        # Dependencias globales
        self.database = DataBase()
        self.settings = Settings(self, f"{BASE_DIR}/")
        self.player_controller = PlayerController(self.database)
        self.board_controller = BoardController()

        # Iniciamos la música de fondo
        self.settings.init_game("background")

        # Vistas
        login = Login(self, self.player_controller, self.settings)
        login.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        dashboard = Dashboard(self, self.player_controller, self.board_controller, self.settings)
        dashboard.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        self.VIEWS = {
            "login": login,
            "dashboard": dashboard,
        }

        # Mostramos por defecto el Login
        self.change_view("login")

    def login_view_reset(self):
        self.VIEWS['login'].entry_name_player_one.focus()
        self.VIEWS['login'].var_name_player_one.set("")
        self.VIEWS['login'].var_name_player_two.set("")
        self.VIEWS['login'].var_message_login.set("")
        self.VIEWS['login'].toplevel_setting = None

    def change_view(self, view_name):
        """Nos permitirá cambiar entre varias vistas dentro de nuestra app."""
        if view_name not in self.VIEWS:
            return

        # Establecemos la configuración dependiendo de cada vista
        self.VIEWS[view_name].set_settings_view()

        # Le damos "focus" a la vista
        self.VIEWS[view_name].tkraise()

if __name__ == "__main__":
    # Instanciamos la aplicación
    app = Application()
    app.mainloop()
