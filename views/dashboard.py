from tkinter import Frame, StringVar, messagebox
from components.button import ActionButtonComponent
from components.card import CardComponent
from components.label import Title, SubTitle
from components.board import BoardComponent
from components.toplevel import SettingsToplevel, HistoryToplevel
from controllers.board_controller import BoardController
from controllers.player_controller import PlayerController
from schemas.player import CreateHistoryDTO
from settings.settings import Settings

class Dashboard(Frame):
    def __init__(self, root, player_controller: PlayerController, board_controller: BoardController, settings: Settings):
        super().__init__(root)
        self.root = root
        self.player_controller = player_controller
        self.board_controller = board_controller
        self.settings = settings

        self.toplevel_window = None
        self.var_card_one = StringVar(value="name_jugador X")
        self.var_card_two = StringVar(value="name_jugador X")
        self.var_turn = StringVar(value="")

        # Variables locales
        columnspan = 2

        # Widgets
        # Título & Subtitulo ==========================================================================================
        label_title = Title("Tablero", self, self.settings)
        label_title.grid(row=0, column=0, columnspan=columnspan, padx=5, pady=5, sticky='nsew')

        # Sub-Título ==================================================================================================
        label_sub_title = SubTitle("¡¡ QUE GANE EL MEJOR !!", self, self.settings)
        label_sub_title.grid(row=1, column=0, columnspan=columnspan, padx=5, pady=5, sticky='nsew')

        # Detalles de las tarjetas
        self.cards = Frame(self, bg=self.settings.get_color("c3"))
        self.cards.columnconfigure(0, weight=1)
        self.cards.columnconfigure(1, weight=1)
        self.cards.columnconfigure(2, weight=1)
        self.cards.grid(row=2, column=0, columnspan=columnspan, sticky='nsew')

        # Cards
        self.card_1 = CardComponent(self.cards, "JUGADOR N°1", self.var_card_one, "user_1.png", self.settings)
        self.card_1.grid(row=0, column=0, padx=5, pady=5, sticky='nsew')
        self.card_2 = CardComponent(self.cards, "TURNO DE:", self.var_turn, "img_turn.png", self.settings)
        self.card_2.grid(row=0, column=1, padx=5, pady=5, sticky='nsew')
        self.card_3 = CardComponent(self.cards, "JUGADOR N°2", self.var_card_two, "user_2.png", self.settings)
        self.card_3.grid(row=0, column=2, padx=5, pady=5, sticky='nsew')

        # Tablero
        self.board = BoardComponent(self, self.settings, self.board_controller)
        self.board.grid(row=3, column=0)

        # Establecer y reflejar las victorias y derrotas de cada jugador.

        # Grupo Acciones
        self.actions = Frame(self, bg=self.settings.get_color("bg"))
        self.actions.grid(row=3, column=1)

        # Acción 1: Nueva Partida
        self.action_1 = ActionButtonComponent(
            self.actions, "Nueva Partida", self.settings, width=20, command=self.new_game
        )
        self.action_1.grid(row=0, column=0, padx=5, pady=5, ipady=5)
        self.action_1.change_bg("c6")

        # Acción 2: Reiniciar Partida
        self.action_2 = ActionButtonComponent(
            self.actions, "Reiniciar Ronda", self.settings, width=20, command=self.reset_game
        )
        self.action_2.grid(row=1, column=0, padx=5, pady=5, ipady=5)
        self.action_2.change_bg("c2")

        # Acción 3: Historial
        self.action_3 = ActionButtonComponent(
            self.actions, "Historial", self.settings, width=20, command=self.history_toplevel
        )
        self.action_3.grid(row=2, column=0, padx=5, pady=5, ipady=5)
        self.action_3.change_bg("c3")

        # Acción 4: Ajustes
        self.action_4 = ActionButtonComponent(
            self.actions, "Ajustes", self.settings, width=20, command=lambda: self.settings_toplevel()
        )
        self.action_4.grid(row=3, column=0, padx=5, pady=5, ipady=5)
        self.action_4.change_bg("c1")

        # Acción 5: Salir
        self.action_5 = ActionButtonComponent(
            self.actions, "Salir", self.settings, width=20, command=self.close_dashboard
        )
        self.action_5.grid(row=4, column=0, padx=5, pady=5, ipady=5)
        self.action_5.change_bg("c4")

    # Nueva Partida
    def new_game(self, is_question: bool = True):
        """Inicia una nueva partida y verifica que no haya partida en proceso."""
        # Verificamos que haya terminado la partida como se debe
        board_data = self.board_controller.analyze_board()

        if board_data.get("status") == "playing":
            if is_question:
                result = messagebox.askyesno(
                    "Juego en proceso",
                    "Primero debes de terminar la partida para poder crear una nueva. ¿Deseas resetear la partida?",
                )

                if result:
                    self.reset_game(is_question=True)

            return

        # Agregamos un nuevo registro de partida al historial de cada jugador
        players = self.player_controller.get_players_in_game()

        for key, player in players.items():
            # Obtenemos al oponente
            opponent_key = "player_2" if key == "player_1" else "player_1"
            opponent = players[opponent_key]

            # Creamos el nuevo historial del jugador
            player.add_new_history(CreateHistoryDTO(
                game_number=len(player.history_game)+1,
                name_opponent=opponent.name_player,
                sign=player.sign_player_in_game,
                result=(
                    "VICTORIA" if board_data.get("winner") == player.sign_player_in_game else
                    "EMPATE" if board_data.get("status") == "draw" else "DERROTA"
                ),
                moves=player.moves_in_game,
                moves_opponent=opponent.moves_in_game,
                winning_line=board_data.get("line")
            ))

        # Reiniciamos la partida
        self.reset_game(False)

        # Partida guardada
        messagebox.showinfo("Partida guardada", "Se creó y guardó un historial para esta partida terminada.")

    # Reiniciamos la partida
    def reset_game(self, is_question: bool = True):
        """Reinicia la ronda actual sin borrar los datos de los jugadores."""
        # Preguntamos
        if is_question:
            response_messabox = messagebox.askyesno("Reiniciar partida", "¿Seguro que quieres reiniciar la partida?")
            if not response_messabox:
                return

        # Efecto de sonido
        self.settings.play("reset_game")

        # Reiniciamos tablero visual + controlador
        self.board.reset_board()

        # Reiniciamos la lista de movimientos
        self.player_controller.get_players_in_game()['player_1'].moves_in_game = []
        self.player_controller.get_players_in_game()['player_2'].moves_in_game = []

        # Elegimos quién empieza la nueva ronda
        self.board_controller.assign_turn()

        # Actualizamos visualmente el jugador que tiene el turno
        self.refresh_turn_and_player_current()

    # TopLevel - Historial
    def history_toplevel(self):
        """TopLevel para mostrar el historial de todas las partidas de cada jugador."""
        # Evitamos que abran +2 TopLevel's
        if self.settings.is_open_toplevel:
            self.toplevel_window.focus()
            return

        # Efecto de sonido al hacer clic en un botón.
        self.settings.play("show_history_game")

        # TopLevel
        self.toplevel_window = HistoryToplevel(
            self.root, self.settings, self.history_controller, "Historial de partidas", 700, 550
        )
        self.toplevel_window.rowconfigure(3, weight=1)

        # Desactivamos el Switch que contiene el TopLevel
        self.toplevel_window.switch_1.switch_1.desactive_switch()
    def history_controller(self, setting_name: str, data):
        """Controla todos los eventos del TopLevel de tipo Historial."""
        if setting_name.lower() == "list_all_players":
            # Obtenemos la tabla (Treeview)
            treeview = self.toplevel_window.treeview

            # Limpiamos la tabla
            for item in treeview.get_children():
                treeview.delete(item)

            # Listado de jugadores según el tipo de listado que mandé el Switch.
            list_players = self.player_controller.get_all_players() if data else self.player_controller.get_players_in_game().values()

            for player in list_players:
                parent_item = treeview.insert(
                    id=player.id_item,
                    parent="",
                    index="end",
                    values=[
                        player.id_item, player.name_player, player.victories, player.deaths, len(player.history_game),
                    ], tags=["item", ]
                )
                for item in player.history_game:
                    treeview.insert(
                        parent_item, index="end", value=[
                            item.game_number, item.name_opponent, item.sign, item.result, item.moves, item.winning_line,
                            player.moves_opponent
                        ], tags=[item.result, ]
                    )

        elif setting_name.lower() == "show_board_game":
            self.toplevel_window.board.display_result(data)

    # TopLevel - Ajustes
    def settings_toplevel(self):
        """TopLevel muestra algunos ajustes del juego."""
        # Si hay algún proceso activo, retornamos hasta que acabe.
        if self.player_controller.get_loadding():
            return

        # Evitamos que abran +2 TopLevel's
        if self.settings.is_open_toplevel:
            self.toplevel_window.focus()
            return

        # Efecto de sonido al hacer clic en un botón.
        self.settings.play("click_button")

        # Creamos una nueva ventana con TopLevel.
        self.toplevel_window = SettingsToplevel(
            self.root, self.settings, self.setting_controller, "Ajustes", 700, 300
        )
    def setting_controller(self, setting_name: str, value: bool):
        """Controla todos los eventos del TopLevel de tipo Ajustes."""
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

    # Cerrar Sesión
    def close_dashboard(self):
        self.root.login_view_reset()
        self.root.change_view("login")

    # Métodos de Dashboard
    def add_move_in_player(self, sign, id_btn):
        """Agrega los "id" de cada botón a la lista de movimientos de cada jugador."""
        players = self.player_controller.get_players_in_game().values()

        for player in players:
            if player.sign_player_in_game == sign:
                player.moves_in_game.append(id_btn)
                continue
            player.moves_opponent.append(id_btn)

    def save_victory_or_death_player(self, result):
        """Guarda e incrementa una victoria o derrota a un jugador."""
        players = self.player_controller.get_players_in_game()

        if result['status'] == "draw":
            messagebox.showinfo("Empate", "Hubo un empate, vuelvan a jugar de nuevo...")
            self.reset_game(is_question=False)
            return

        # Sumamos las victorias o derrotas dependiendo el caso
        if players['player_1'].sign_player_in_game == result['winner']:
            players['player_1'].victories += 1
            players['player_2'].deaths += 1
        if players['player_2'].sign_player_in_game == result['winner']:
            players['player_2'].victories += 1
            players['player_1'].deaths += 1

        # Creamos una nueva partida
        self.new_game()

    def refresh_turn_and_player_current(self):
        turn_current = self.player_controller.get_turn_and_player_current(self.board_controller.get_turn())
        self.var_turn.set(turn_current)

        # Pintamos las card de los nombres según turno
        if str(self.var_card_one.get()).lower() == str(turn_current).lower():
            self.card_1.config(bg=self.settings.get_color("c5"))
            self.card_3.config(bg=self.settings.get_color("bg"))
        if str(self.var_card_two.get()).lower() == str(turn_current).lower():
            self.card_3.config(bg=self.settings.get_color("c5"))
            self.card_1.config(bg=self.settings.get_color("bg"))
    def set_settings_view(self):
        """Al usarla, aplicará las configuraciones de la pantalla."""
        # Configuración de Root
        self.settings.set_title("Dashboard")
        self.settings.set_geometry("900x550")
        self.root.columnconfigure(0, weight=1)

        # Configuracion de Widget actual (Login)
        self.columnconfigure(0, weight=1)
        self.config(bg=self.settings.get_color('bg'))

        # Establecer datos en dashboard
        players = self.player_controller.get_players_in_game()
        self.var_card_one.set(
            f"{players['player_1'].get_sign_player_in_game()} | {players['player_1'].get_name_player()}"
        )
        self.var_card_two.set(
            f"{players['player_2'].get_sign_player_in_game()} | {players['player_2'].get_name_player()}"
        )

        # Asignamos el turno
        self.board_controller.assign_turn()

        # Mostramos el turno actual de forma visual en dashboard.
        self.refresh_turn_and_player_current()
