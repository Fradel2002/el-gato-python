from tkinter import Frame, Label
from components.button import SwitchButtonComponent
from components.label import ShowImage

class CardComponent(Frame):
    def __init__(self, parent, title_text, text_var, url_img, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings

        # Configuración de la Card
        self.config(
            bg=self.settings.get_color("bg"),
            bd=2,
            relief="ridge"
        )
        self.columnconfigure(1, weight=1)

        # Imagen PNG
        self.label_img = ShowImage(url_img, self, self.settings)
        self.label_img.grid(row=0, column=0, rowspan=2, padx=2, pady=2, sticky='nsew')

        # Contenedor de Texto Label + Variable dinámica
        self.container = Frame(self, bg=self.cget('bg'), )
        self.container.columnconfigure(0, weight=1)
        self.container.grid(row=0, column=1, padx=2, pady=2, sticky='nsew')

        # Texto Label
        self.label_one_static = Label(
            self.container, text=title_text, bg=self.cget('bg'), fg=self.settings.get_color('c3'),
            anchor="w", font=self.settings.get_font("body")
        )
        self.label_one_static.grid(row=0, column=0, padx=2, pady=2, sticky='nsew')

        # Variable dinámica
        self.label_two_dynamic = Label(
            self.container, text="" if type(text_var) != str else text_var, bg=self.cget('bg'), anchor="w",
            fg=self.settings.get_color('c1'), width=25, justify="left"
        )
        self.label_two_dynamic.grid(row=1, column=0, padx=2, pady=2, sticky='nsew')

        if type(text_var) != str:
            self.label_two_dynamic.config(textvariable=text_var)

class CardSwitchComponent(CardComponent):
    def __init__(self, parent, title_text, text_var, url_img, settings, func_command, *args, **kwargs):
        super().__init__(parent, title_text, text_var, url_img, settings,*args, **kwargs)
        # Agregamos el Switch dentro del componente heredado: "CardComponent".
        self.switch_1 = SwitchButtonComponent(self.container, func_command, settings)
        self.switch_1.grid(row=0, column=1, rowspan=2, padx=2, pady=2, sticky='nsew')
