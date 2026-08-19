from tkinter import Frame, messagebox
from components.button import BoardButtonComponent
from controllers.board_controller import BoardController
from settings.settings import Settings

class BoardBaseComponent(Frame):
    """Configuración general para cualquier Tablero (Board)"""

    def __init__(self, parent, settings: Settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings

        # Configuración del trablero
        self.config(bg=self.settings.get_color('bg'), )

        # Variables locales
        width = 4
        height = 1

        var_padx = 10
        var_ipadx = 5

        # Buttons (casillas)
        self.buttons = []

        for index in range(9):
            # Botón Componente (casilla del juego)
            button = BoardButtonComponent(self, "", self.settings, width=width, height=height)

            # id de cada botón para luego usarlo y poder pintarlo
            button.id_btn = index

            # Calculamos dinamicamente el row y column para cada botón
            row = index // 3
            column = index % 3

            # Ubicamos cada botón
            button.grid(row=row, column=column, padx=var_padx, pady=var_padx, ipadx=var_ipadx, ipady=var_ipadx)

            # Le agregamos un evento a cada botón
            button.bind("<ButtonRelease-1>", self.execute_action)

            # Agregamos el botón a la lista de botones
            self.buttons.append(button)

    def execute_action(self, event):
        """Ejecuta una acción al precionar una casilla (botón)"""
        pass

    def paint_pictures(self, line_board: list):
        """Pintamos el ganador dependiendo la lista de id's pasados en "line_board". El "line_board" []"""
        # Múscia de ganador
        self.settings.play("winning")

        # Pintamos las casillas del ganador(a)
        for button in self.buttons:
            if int(button.id_btn) in line_board:
                button.config(bg=self.settings.get_color("c5"))

class BoardComponent(BoardBaseComponent):
    """Esta clase hace referencia a que es un componente que crea el "Tablero" del juego en el Dashboard."""

    def __init__(self, parent, settings, board_controller: BoardController, *args, **kwargs):
        super().__init__(parent, settings, *args, **kwargs)
        # Dependencias globales
        self.board_controller = board_controller

    def reset_board(self):
        """Reinicia visualmente y lógicamente el tablero."""
        # Reiniciamos la lógica del tablero
        self.board_controller.reset_round()

        # Reiniciamos visualmente las casillas
        for button in self.buttons:
            button.config(text="", state="normal", bg=self.settings.get_color("bg"))

    def execute_action(self, event):
        # Verificamos que suelte el clic dentro del cuadrado
        if (
                int(event.x) <= 0 or int(event.y) <= 0 or
                event.x > event.widget.winfo_width() or
                event.y > event.widget.winfo_height()
        ):
            return

        # No podemos modificar una casilla ya jugada o desabilitada
        if event.widget.cget("text") != "" or event.widget.cget("state") == "disabled":
            return

        # Aplicamos sonido de clic
        self.settings.play('click_box')

        # Realizamos el movimiento
        result_move = self.board_controller.make_move(int(event.widget.id_btn))
        if not result_move:
            messagebox.showerror("Error de movimiento", "Hubo un error al intentar hacer el movimiento.")
            return

        # Establecemos el signo visualmente en el botón (casilla)
        event.widget.config(text=self.board_controller.get_turn())

        # Analizamos el tablero que no haya ganadores o empates para poder continuar jugando
        result = self.board_controller.analyze_board()

        # Agregamos el movimiendo de casilla al jugador
        self.parent.add_move_in_player(self.board_controller.get_turn(), int(event.widget.id_btn))

        # Si ya terminó la partida, mostramos resultados
        if result["status"] != "playing":
            # Mostramos los resultados en el tablero de forma visual
            self.show_result_in_board(result)

            # Sumamos las victorias y derrotas de cada jugador. No colocar dentro del metodo: self.show_result_in_board
            # porque ese metodo se usará cuando querramos mostrar la victoria/derrota de forma gráfica a un jugador.
            self.parent.save_victory_or_death_player(result)
            return

        # Cambiamos turno
        self.board_controller.next_turn()

        # Mostramos el turno en el dashboard
        self.parent.refresh_turn_and_player_current()

    def show_result_in_board(self, result):
        """
            Reflejamos el resultado en el tablero, es decir, se coloreará las casillas ganadas.
            result: {'status': 'winner', 'winner': 'O', 'loser': 'X', 'line': [0, 4, 8]}
        """
        if result['line'] is not None:
            # Pintamos las casillas ganadoras
            self.paint_pictures(result['line'])

        # Disabilitamos las casillas
        for button in self.buttons:
            button.config(state="disabled")

class DisplayBoardComponent(BoardBaseComponent):
    """Componente para mostrar el resultado final de una partida de forma visual."""
    def __init__(self, parent, settings, *args, **kwargs):
        super().__init__(parent, settings, *args, **kwargs)

        for button in self.buttons:
            button.config(state="disabled", cursor="arrow", width=None, height=None)
            button.grid_configure(padx=5, pady=5, ipadx=0, ipady=0, sticky="nsew")
            button.bind("<ButtonRelease-1>", "break")

        self.config(bg=self.settings.get_color('bg'), )

    def display_result(self, data):
        values = data.get("values")

        result = str(values[3]).upper()

        my_sign = str(values[2]).upper()
        opponent_sign = "O" if my_sign == "X" else "X"

        my_moves = list(map(int, str(values[4]).split()))
        winning_line = (
            list(map(int, str(values[5]).split()))
            if values[5] not in (None, "None")
            else []
        )
        opponent_moves = list(map(int, str(values[6]).split()))

        # Limpiamos el tablero anterior
        self.reset_display()

        # Pintamos movimientos y signos
        self.paint_history("my_move", my_moves, my_sign)
        self.paint_history("move_opponent", opponent_moves, opponent_sign)

        # Pintamos por encima únicamente el color de la línea ganadora
        if winning_line:
            type_paint = (
                "my_victory"
                if result == "VICTORIA"
                else "opponent_victory"
            )

            self.paint_history(type_paint, winning_line)

    def paint_history(self, type_paint, line_board, sign=None):
        """Pinta las casillas del tablero del historial."""
        colors = {
            "my_move": "c6",  # Azul
            "move_opponent": "c3",  # Gris
            "my_victory": "c5",  # Verde
            "opponent_victory": "c4",  # Rojo
        }

        color = colors.get(type_paint)

        if not color:
            return

        for button in self.buttons:
            if button.id_btn in line_board:
                button.config(bg=self.settings.get_color(color))

                if sign is not None:
                    button.config(text=sign)

    def reset_display(self):
        """Limpia visualmente el tablero del historial."""
        for button in self.buttons:
            button.config(
                text="",
                bg=self.settings.get_color("bg")
            )
