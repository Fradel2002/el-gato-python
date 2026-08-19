from tkinter import Button, Frame

class LoginButtonComponent(Button):
    def __init__(self, parent, text, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings

        self.config(
            text=text,
            font=self.settings.get_font('button'),
            cursor="hand2",
            bg=self.settings.get_color('c6'),
            fg = self.settings.get_color('c0'),
            activebackground = self.settings.get_color('c3'),
            activeforeground = self.settings.get_color('c1'),
        )

class SettingsGameButtonComponent(Button):
    def __init__(self, parent, text, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings

        self.config(
            text=text,
            cursor="hand2",
            bg=self.settings.get_color('c1'),
            fg=self.settings.get_color('bg'),
            font=self.settings.get_font('button'),
            activebackground=self.settings.get_color('c6'),
            activeforeground=self.settings.get_color('bg'),
        )

class BoardButtonComponent(Button):
    def __init__(self, parent, text, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.number_btn = None
        self.parent = parent
        self.settings = settings

        self.config(
            text=text,
            bd=1,
            relief="groove",
            bg=self.settings.get_color('bg'),
            fg=self.settings.get_color('c1'),
            cursor="hand2",
            font=self.settings.get_font('button_board'),
        )

class ActionButtonComponent(Button):
    def __init__(self, parent, text, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings

        self.config(
            text=text,
            bd=1,
            bg=self.settings.get_color('c1'),
            fg=self.settings.get_color('c0'),
            cursor="hand2",
            font=self.settings.get_font('button'),
        )

    def change_bg(self, color_name):
        self.config(bg=self.settings.get_color(color_name))

class SwitchButtonComponent(Frame):
    """
        Es un Switch Button que permite preguntar algo y establece una configuración dependiendo el valor que puede ser
        True o False. Para obtener su estado se deberá pasar una "func_command" que lo obtenga.
        :parameter func_command: Se le debe de pasar una función lamba. Ejemplo: func_command("type_config: str", value)
    """
    def __init__(self, parent, func_command, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.func_command = func_command
        self.settings = settings

        # Variables
        self.state_switch = False

        # Configuración del contenedor - Frame()
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        self.config(
            bd=1,
            relief="groove",
            bg=self.settings.get_color('bg'),
        )

        # Button 1
        self.btn_1 = Button(self, text="NO", bd=0, relief="flat", bg=self.cget("bg"), command=self.desactive_switch)
        self.btn_1.config(cursor="hand2")
        self.btn_1.grid(row=0, column=0, padx=1, pady=1, ipadx=5, ipady=5, sticky='nsew')

        # Button 2
        self.btn_2 = Button(self, text="SÍ", bd=0, relief="flat", bg=self.cget("bg"), command=self.active_switch)
        self.btn_2.config(cursor="hand2")
        self.btn_2.grid(row=0, column=1, padx=1, pady=1, ipadx=5, ipady=5, sticky='nsew')

    def desactive_switch(self):
        """Desactiva el switch. Este metodo es privado."""
        self.state_switch = False

        self.btn_1.config(
            bg=self.settings.get_color("c1"),
            fg=self.settings.get_color("c0"),
            activebackground=self.settings.get_color("c3"),
            activeforeground=self.settings.get_color("c1"),
        )
        self.btn_2.config(
            bg=self.settings.get_color("c3"),
            fg=self.settings.get_color("c1"),
            activebackground=self.settings.get_color("c5"),
            activeforeground=self.settings.get_color("c0"),
        )

        self.func_command(self.state_switch)
    def active_switch(self):
        """Activa el switch. Este metodo es privado."""
        self.state_switch = True

        self.btn_1.config(
            bg=self.settings.get_color("c3"),
            fg=self.settings.get_color("c1"),
            activebackground=self.settings.get_color("c1"),
            activeforeground=self.settings.get_color("c0"),
        )
        self.btn_2.config(
            bg=self.settings.get_color("c5"),
            fg=self.settings.get_color("c0"),
            activebackground = self.settings.get_color("c3"),
            activeforeground = self.settings.get_color("c5"),
        )

        self.func_command(self.state_switch)
