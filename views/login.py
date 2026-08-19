from tkinter import Frame, StringVar
from components.button import LoginButtonComponent, SettingsGameButtonComponent
from components.entry import NamePlayer
from components.toplevel import SettingsToplevel
from controllers.player_controller import PlayerController
from schemas.exceptions import (
    UserNameInvalidException, UserExistsException, UserNotFoundException, InputsEmptyException
)
from schemas.player import LoginAppDTO
from settings.settings import Settings
from components.label import ShowGif, Title, SubTitle, ShowMessage

class Login(Frame):
    """
        Creará la pantalla login para poder iniciar a jugar. Recopilará información.
        :parameter root: Encargado de manejar y abarcar el hilo principal de toda la app.
        :parameter player_controller: Se requiere un controlador para que él pueda administrar los datos y validaciones.
        :parameter settings: Contendrá configuraciones que necesite la app. Por ejemplo: El tema de la app.
    """
    def __init__(self, root, player_controller: PlayerController, settings: Settings) -> None:
        super().__init__(root)
        # Instancias de dependencias globales
        self.root = root
        self.player_controller = player_controller
        self.settings = settings

        # Variables
        self.var_name_player_one = StringVar()
        self.var_name_player_two = StringVar()
        self.var_message_login = StringVar()

        # Variables en TopLevel's
        self.toplevel_setting = None

        # Widgets
        # Gif
        gif = ShowGif("cat_in_box", self, self.settings)
        gif.grid(row=0, column=0, padx=5, pady=5, sticky='nsew')

        # Título =====================================================================================================
        label_title = Title("Iniciar Partida", self, self.settings)
        label_title.grid(row=1, column=0, padx=5, pady=5, sticky='nsew')

        # Sub-Título ==================================================================================================
        label_sub_title = SubTitle("Introduzca los nombres de los jugadores.", self, self.settings)
        label_sub_title.grid(row=2, column=0, padx=5, pady=5, sticky='nsew')

        # Nombre jugador N.º 1.
        self.entry_name_player_one = NamePlayer(
            self, "user_1.png", "Nombre jugador N° 1:", self.var_name_player_one, self.settings
        )
        self.entry_name_player_one.grid(row=3, column=0, padx=5, pady=5, ipady=5, ipadx=5, sticky='nsew')
        self.entry_name_player_one.focus()
        self.entry_name_player_one.add_event(self.event_select_combobox)

        # Nombre jugador N.º 2.
        self.entry_name_player_two = NamePlayer(
            self, "user_2.png", "Nombre jugador N° 2:", self.var_name_player_two, self.settings
        )
        self.entry_name_player_two.grid(row=4, column=0, padx=5, pady=5, ipady=5, ipadx=5, sticky='nsew')
        self.entry_name_player_two.add_event(self.event_select_combobox)

        # Contenedor de acciones (botones)
        frame_btns = Frame(self, bg=self.settings.get_color('bg'))
        frame_btns.columnconfigure(0, weight=1)
        frame_btns.columnconfigure(1, weight=1)
        frame_btns.grid(row=5, column=0, sticky='nsew')

        # Botón 1 - Ajustes
        btn1 = SettingsGameButtonComponent(frame_btns, "Ajustes", self.settings,
                                           command=lambda: self.toplevel_settings_game())
        btn1.grid(row=0, column=0, padx=5, pady=15, ipadx=50, ipady=7)

        # Botón 2 - Iniciar Sesión
        btn2 = LoginButtonComponent(frame_btns, "Ingresar", self.settings, command=lambda: self.login_game())
        btn2.grid(row=0, column=1, padx=5, pady=15, ipadx=50, ipady=7)

        # Establecemos los símbolos
        self.entry_name_player_one.set_value_combobox("X")
        self.entry_name_player_two.set_value_combobox("O")

        # Mensaje
        self.show_message_login = ShowMessage(self, self.var_message_login, self.settings)
        self.show_message_login.grid(row=7, column=0, padx=5, pady=5, sticky='nsew')

    def login_game(self) -> None:
        try:
            if self.player_controller.get_loadding():
                self.show_message("error", "Espere un momento por favor...")
                return
            if self.entry_name_player_one.get_value_combobox() == "" or self.entry_name_player_two.get_value_combobox() == "":
                self.show_message("error", "Debe de seleccionar un símbolo de marca.")
                return

            if self.var_name_player_one.get() == self.var_name_player_two.get():
                self.show_message("error", "No puede establecer nombres iguales.")
                return

            # Efecto de clic
            self.settings.play("click_button")

            self.show_message("success", "Iniciando partida...")

            players = LoginAppDTO(
                name_player_one=self.var_name_player_one.get().title().strip(),
                name_player_two=self.var_name_player_two.get().title().strip()
            )

            self.player_controller.login(players, self.finish_request_login)

        except (UserNameInvalidException, UserExistsException, UserNotFoundException,
                InputsEmptyException) as message_error:
            self.show_message("error", str(message_error))
    def finish_request_login(self, result):
        self.player_controller.finish_loadding()

        # Guardamos los datos de los jugadores y mostramos un mensaje
        set_player = self.player_controller.set_players(result['player_1'], result['player_2'])
        self.show_message("success", set_player['message'])

        # Establecemos los signos a cada jugador
        players = self.player_controller.get_players_in_game()
        players['player_1'].set_sign_player_in_game(self.entry_name_player_one.get_value_combobox())
        players['player_2'].set_sign_player_in_game(self.entry_name_player_two.get_value_combobox())

        # Mostramos el dashboard
        self.root.change_view('dashboard')
    def show_message(self, type_message: str, message: str):
        """
            Muestra el mensaje y adicionalmente debes de pasar el parámetro: "type_message".
            type_message: success | error
        """
        self.show_message_login.type_message(type_message)
        self.var_message_login.set(message)

    def event_select_combobox(self, event):
        """
            Evento que se ejecuta cuando se selecciona una opción del combobox. Por ejemplo:
            Combobox de los signos que se encuentran en el login.
        """
        if event.widget == self.entry_name_player_one.get_obj_combobox():
            combobox_1 = event.widget
            if combobox_1.get() == "X":
                self.entry_name_player_two.set_value_combobox("O")
            if combobox_1.get() == "O":
                self.entry_name_player_two.set_value_combobox("X")

        if event.widget == self.entry_name_player_two.get_obj_combobox():
            combobox_2 = event.widget
            if combobox_2.get() == "X":
                self.entry_name_player_one.set_value_combobox("O")
            if combobox_2.get() == "O":
                self.entry_name_player_one.set_value_combobox("X")

    def toplevel_settings_game(self):
        """TopLevel muestra algunos ajustes del juego."""
        # Si hay algún proceso activo, retornamos hasta que acabe.
        if self.player_controller.get_loadding():
            return

        # Evitamos que abran +2 TopLevel's
        if self.settings.is_open_toplevel:
            if self.toplevel_setting is not None:
                self.toplevel_setting.focus()
            return

        # Efecto de sonido al hacer clic en un botón.
        self.settings.play("click_button")

        # Creamos una nueva ventana con TopLevel.
        self.toplevel_setting = SettingsToplevel(
            self.root, self.settings, self.controller_toplevel, "Ajustes", 700, 300
        )

        # Acciones
        btn1 = LoginButtonComponent(
            self.toplevel_setting, "Cerrar Ventana", self.settings, command=lambda: self.toplevel_setting.close_toplevel()
        )
        btn1.grid(row=3, column=0, padx=5, pady=15, ipadx=50, ipady=7)

        self.settings.is_open_toplevel = True
    def controller_toplevel(self, setting_name: str, value: bool):
        """Controla todos los eventos de cada switch de los TopLevel."""
        if setting_name.lower() == "music":
            # Si ya está en el estado solicitado, no hacemos nada.
            if value == self.settings.is_music:
                return

            # Cambiamos el estado
            if value:
                self.settings.init_game("background")
            else:
                self.settings.stop_music()

            # Actualizamos el estado actual
            self.settings.is_music = value

    def set_settings_view(self):
        """Establece la configuración de la vista: "Login"."""
        # Configuración de Root
        self.settings.set_title("Login")
        self.settings.set_geometry("380x550")
        self.root.columnconfigure(0, weight=1)

        # Configuracion de Widget actual (Login)
        self.columnconfigure(0, weight=1)
        self.config(bg=self.settings.get_color('bg'))
