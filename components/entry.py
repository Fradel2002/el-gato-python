from tkinter import Frame, Label, Entry
from tkinter.ttk import Combobox
from components.label import ShowImage

class NamePlayer(Frame):
    def __init__(self, parent, url_img, sub_title, var_entry, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings

        # Configuración del Frame - Contenedor
        self.config(
            relief="ridge",
            bd=2,
            bg=self.settings.get_color("bg"),
        )
        self.columnconfigure(1, weight=1)

        # Configuración del Label - Texto de etiqueta
        self.label = Label(
            self,
            anchor="w",
            text=sub_title,
            bg=self.cget("bg"),
            fg=self.settings.get_color("c1"),
            font=self.settings.get_font('body'),
        )
        self.label.grid(row=0, column=0, columnspan=3, padx=5, pady=5, sticky='nsew')

        # Imagen
        self.label2 = ShowImage(url_img, self, self.settings)
        self.label2.grid(row=1, column=0, padx=5, pady=5, sticky='nsew')

        # Configuración del Entry - Campo donde se escribe
        self.entry = Entry(
            self,
            textvariable=var_entry,
            justify="center",
            relief="sunken",
            bd=1,
            highlightthickness=0,
            selectbackground="black",
            selectforeground="black",
            cursor="xterm",
            bg=self.cget("bg"),
            fg=self.label.cget("fg"),
            font=self.label.cget("font"),
        )
        self.entry.grid(row=1, column=1, padx=5, ipady=5, ipadx=5, sticky='nsew')

        # Combobox
        self.combobox = Combobox(
            self,
            state="readonly",
            width=2,
            height=2,
            justify="center",
            font=self.settings.get_font('body'),
            cursor="hand2",
            values=["X", "O"],
        )
        self.combobox.grid(row=1, column=2, padx=5, pady=5, sticky='nsew')

    def get_obj_combobox(self):
        return self.combobox

    def get_value_combobox(self):
        return self.combobox.get()

    def set_value_combobox(self, index_value):
        self.combobox.set(index_value)

    def add_event(self, var_func):
        self.combobox.bind("<<ComboboxSelected>>", var_func)

    def focus(self):
        self.entry.focus()
