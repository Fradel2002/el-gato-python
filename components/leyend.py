from tkinter import Frame, Label

from components.label import SubTitle


class LeyendComponent(Frame):
    def __init__(self, parent, settings, dict_data):
        super().__init__(parent)
        self.settings = settings

        self.config(bd=2, relief="groove", bg=self.settings.get_color("bg"), )

        # Titulo
        self.title_leyend = SubTitle("Leyendas:", self, self.settings)
        self.title_leyend.grid(row=0, column=0)

        # Leyendas
        for row, (color, description) in enumerate(dict_data.items()):
            # Label del color
            label_color = Label(self, text=color, bg=color, fg=self.settings.get_color("c0"), padx=10, pady=5)
            label_color.grid(row=row+1, column=0, padx=(5, 2), pady=2, sticky="ew")

            # Label de descripción
            label_description = Label(self, text=description, bg=self.settings.get_color("bg"), anchor="w", padx=10, pady=5)
            label_description.grid(row=row+1, column=1, padx=(2, 5), pady=2, sticky="ew")

        self.columnconfigure(1, weight=1)
