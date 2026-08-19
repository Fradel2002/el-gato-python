from tkinter import Toplevel, ttk, Frame
from components.board import DisplayBoardComponent
from components.button import LoginButtonComponent, ActionButtonComponent
from components.card import CardSwitchComponent
from components.label import Title, SubTitle
from components.legend import LegendComponent


class BaseToplevel(Toplevel):
    """
        Configuración general para todas las TopLevel.
    """
    def __init__(self, root, settings, title="", width=500, height=300):
        super().__init__(root)
        self.settings = settings
        self.settings.is_open_toplevel = True

        # Configuración general
        self.focus()
        self.title(f"{self.settings.get_title()} | {title}")
        self.geometry(f"{width}x{height}")
        self.resizable(False, False)
        self.config(bg=self.settings.get_color("bg"), )

        # Configuración de la columna
        self.columnconfigure(0, weight=1)

        # Evento de protocolo de cerrar ventana
        self.protocol("WM_DELETE_WINDOW", self.close_toplevel)

        # Centramos la TopLevel
        self.settings.center_window(self, width=width, height=height)

    def close_toplevel(self):
        self.settings.play("close_toplevel")
        self.settings.is_open_toplevel = False
        self.destroy()

class SettingsToplevel(BaseToplevel):
    """
        :parameter func_administration_toplevel: Se le debe de mandar el tipo y un bool. Ejemplo:
        func_administration_toplevel("close_window", True)
    """
    def __init__(self, parent, settings, func_administration_toplevel, title="", width=500, height=300):
        super().__init__(parent, settings, title, width, height)
        self.func_administration_toplevel = func_administration_toplevel

        # Widgets
        # Título =====================================================================================================
        label_title = Title("Ajustes", self, self.settings)
        label_title.grid(row=0, column=0, padx=5, pady=5, sticky='nsew')

        # Sub-Título ==================================================================================================
        label_sub_title = SubTitle(
            "Tenga en cuenta que al reiniciar el juego se perderán los ajustes establecidos.", self, self.settings
        )
        label_sub_title.grid(row=1, column=0, padx=5, pady=5, sticky='nsew')

        # Ajustes
        # Sonido de fondo
        self.setting_1 = CardSwitchComponent(
            self, "Música de fondo", "Música de fondo que tiene el juego.",
            "music.png", self.settings, lambda value: func_administration_toplevel("music", value)
        )
        self.setting_1.grid(row=2, column=0, padx=5, pady=5, sticky='nsew')

        # Establecemos configuración guardada de forma predeterminada
        if self.settings.is_music:
            self.setting_1.switch_1.active_switch()
        else:
            self.setting_1.switch_1.desactive_switch()

        # Acciones
        self.btn1 = LoginButtonComponent(self, "Cerrar Ventana", self.settings, command=lambda: self.close_toplevel())
        self.btn1.grid(row=3, column=0, padx=5, pady=15, ipadx=50, ipady=7)

class HistoryToplevel(BaseToplevel):
    def __init__(self, root, settings, func_administration_toplevel, title="", width=500, height=300):
        super().__init__(root, settings, title, width, height)
        self.func_administration_toplevel = func_administration_toplevel

        # Widgets
        # Título =====================================================================================================
        label_title = Title(title, self, self.settings)
        label_title.grid(row=0, column=0, padx=5, pady=5, sticky='nsew')

        # Sub-Título ==================================================================================================
        label_sub_title = SubTitle("Historial de todas las partidas jugadas hasta el momento.", self, self.settings)
        label_sub_title.grid(row=1, column=0, padx=5, pady=5, sticky='nsew')

        # Estilos
        style = ttk.Style()
        style.theme_use("clam") # clam, alt, default

        style.configure(
            "Treeview",
            background=self.settings.get_color('bg'),
            foreground=self.settings.get_color('c1'),
            rowheight=20,
            fieldbackground=self.settings.get_color('bg'),
            font=self.settings.get_font('body')
        )
        style.configure(
            "Treeview.Heading",
            font=self.settings.get_font('subtitle'),
            background=self.settings.get_color('c1'),
            foreground=self.settings.get_color('c0'),
            activebackground=self.settings.get_color('c1'),
            activeforeground=self.settings.get_color('c0'),
        )
        style.map(
            "Treeview",
            foreground=[ ("selected", self.settings.get_color('c0')), ],
            background=[ ("selected", self.settings.get_color('c2')), ]
        )

        # Switch para ver todos los jugadores o solo los que están en partida actualmente
        self.switch_1 = CardSwitchComponent(
            self, "Listas todos los jugadores",
            "Al estar activada esta opción, se verán todos los jugadores. Caso contrario, solo se verán los 2 "
            "jugadores \nque están jugando actualmente.",
            "user_1.png", self.settings, lambda value: self.func_administration_toplevel("list_all_players", value)
        )
        self.switch_1.grid(row=2, column=0, padx=5, pady=5, sticky='nsew')

        # Mostramos las partidas
        self.treeview = ttk.Treeview(self, columns=["1", "2", "3", "4", "5"], show="headings")
        self.treeview.grid(row=3, column=0, padx=5, pady=5, sticky='nsew')
        self.treeview.bind("<Motion>", "break")

        # Heading (encabezados)
        self.treeview.heading(column="1", text="ID", anchor="center")
        self.treeview.heading(column="2", text="Nombre jugador", anchor="n")
        self.treeview.heading(column="3", text="N° Victorias", anchor="center")
        self.treeview.heading(column="4", text="N° Derrotas", anchor="center")
        self.treeview.heading(column="5", text="N° Partidas Jugadas", anchor="center")

        # Columns (columnas)
        self.treeview.column(column="1", width=25, minwidth=25, stretch=False, anchor='center')
        self.treeview.column(column="2", width=100, minwidth=100, stretch=True, anchor='w')
        self.treeview.column(column="3", width=20, minwidth=20, stretch=True, anchor='center')
        self.treeview.column(column="4", width=20, minwidth=20, stretch=True, anchor='center')
        self.treeview.column(column="5", width=30, minwidth=30, stretch=True, anchor='center')

        # Configuración de estilos en los Tags
        self.treeview.tag_configure(
            "item", background=self.settings.get_color("bg"), foreground=self.settings.get_color("c1"),
            font=self.settings.get_font('button')
        )
        self.treeview.tag_configure(
            "VICTORIA", background=self.settings.get_color("c5"), foreground=self.settings.get_color("c0"),
            font=self.settings.get_font('body')
        )
        self.treeview.tag_configure(
            "DERROTA", background=self.settings.get_color("c4"), foreground=self.settings.get_color("c0"),
            font=self.settings.get_font('body')
        )

        # Eventos
        self.treeview.bind("<<TreeviewOpen>>", self.on_open_history)
        self.treeview.bind("<<TreeviewClose>>", self.on_close_history)
        self.treeview.bind("<Double-1>", self.on_double_click_history)

        # Acciones
        self.btn1 = ActionButtonComponent(self, "Cerrar Ventana", self.settings, command=lambda: self.close_toplevel())
        self.btn1.grid(row=4, column=0, padx=5, pady=10, ipadx=50, ipady=7)
        self.btn1.change_bg("c4")

        # Creación del tablero que mostrará los resultados guardados.
        self.frame_container_board = Frame(self, bg=self.settings.get_color("bg"), )
        self.frame_container_board.grid(row=0, column=1, rowspan=5, padx=5, pady=5, sticky='nsew')

        # Ocultamos por defecto el "frame_container_board" pero ya conserva su posición al haberse creado antes.
        self.frame_container_board.grid_remove()

        # Leyenda
        legend_data = {
            self.settings.get_color("c6"): "Mis movimientos",
            self.settings.get_color("c3"): "Movimientos del oponente",
            self.settings.get_color("c5"): "Línea ganadora propia",
            self.settings.get_color("c4"): "Línea ganadora del oponente",
        }
        legend = LegendComponent(parent=self.frame_container_board, settings=self.settings, dict_data=legend_data)
        legend.grid(row=0, column=0, sticky="ew")

        # Mostramos el tablero
        self.board = DisplayBoardComponent(self.frame_container_board, self.settings)
        self.board.grid(row=1, column=0, padx=5, pady=5, sticky='nsew')

        # Acciones de "frame_container_board".
        self.btn2 = ActionButtonComponent(
            self.frame_container_board, "Cerrar Tablero", self.settings,
            command=lambda: self.frame_container_board.grid_remove()
        )
        self.btn2.grid(row=2, column=0, padx=5, pady=10, ipadx=50, ipady=7)
        self.btn2.change_bg("c3")

    def on_open_history(self, event):
        treeview = event.widget
        treeview.after(1, lambda: self.update_history_headings(treeview))
    def on_close_history(self, event):
        treeview = event.widget
        treeview.after(1, lambda: self.update_history_headings(treeview))

    def on_double_click_history(self, event):
        treeview = event.widget

        # Detectamos la fila donde hizo doble clic
        item_id = treeview.identify_row(event.y)

        if not item_id:
            return

        # Obtenemos el padre
        parent_id = treeview.parent(item_id)

        # Si no tiene padre significa que hizo doble clic
        # sobre un jugador, no sobre una partida
        if not parent_id:
            return

        values = treeview.item(item_id, "values")

        self.frame_container_board.grid()
        self.func_administration_toplevel("show_board_game", { "parent_id": parent_id, "values": values })

    def close_board(self):
        # Quitamos reconfiguración de TopLevel cuando se cierra el trablero.
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)

    @staticmethod
    def update_history_headings(treeview):
        has_open_parent = False

        for item_id in treeview.get_children():
            if treeview.item(item_id, "open"):
                has_open_parent = True
                break

        if has_open_parent:
            treeview.heading("#1", text="ID")
            treeview.heading("#2", text="Oponente")
            treeview.heading("#3", text="Signo")
            treeview.heading("#4", text="Resultado")
            treeview.heading("#5", text="Movimientos")
        else:
            treeview.heading("#1", text="ID")
            treeview.heading("#2", text="Nombre jugador")
            treeview.heading("#3", text="N° Victorias")
            treeview.heading("#4", text="N° Derrotas")
            treeview.heading("#5", text="N° Partidas Jugadas")
