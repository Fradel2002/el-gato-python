from tkinter import Label
from PIL import Image, ImageTk

class ShowGif(Label):
    def __init__(self, name_gif, parent, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        # Constantes
        self.parent = parent
        self.settings = settings

        # Estilos
        self.config(bg=self.settings.get_color("bg"))

        # Variables
        self.frames = []

        gif = Image.open(str(self.settings.get_path()) + f"assets/gifs/{name_gif}.gif")

        try:
            while True:
                frame = gif.copy()
                frame = frame.resize((100, 100), Image.Resampling.LANCZOS)
                frame = ImageTk.PhotoImage(frame)
                self.frames.append(frame)
                gif.seek(len(self.frames))
        except EOFError:
            pass

        self.frame_index = 0

        self.animate()

    def animate(self):
        self.config(image=self.frames[self.frame_index])

        self.frame_index += 1

        if self.frame_index >= len(self.frames):
            self.frame_index = 0

        self.parent.after(35, self.animate)

class Title(Label):
    def __init__(self, title, parent, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        # Constantes
        self.parent = parent
        self.settings = settings

        # Estilos
        self.config(
            text=title,
            bg=self.settings.get_color('c2'),
            fg=self.settings.get_color('c0'),
            font=self.settings.get_font('title'),
            bd=2,
            relief="sunken",
        )

class SubTitle(Label):
    def __init__(self, title, parent, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings
        self.config(
            text=title,
            bg=self.settings.get_color('bg'),
            fg=self.settings.get_color('c3'),
            font=self.settings.get_font('subtitle'),
        )

class ShowMessage(Label):
    def __init__(self, parent, text_var, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.parent = parent
        self.settings = settings

        self.config(
            text="",
            textvariable=text_var,
            bg=self.settings.get_color('bg'),
            fg=self.settings.get_color('bg'), # Color del background por defecto
            font=self.settings.get_font('body')
        )

    def type_message(self, type_message: str) -> None:
        """Tipos de mensajes: success | error"""
        if type_message.lower() == "success":
            self.config(fg=self.settings.get_color('c5'))
            return

        self.config(fg=self.settings.get_color('c4'))

class ShowImage(Label):
    def __init__(self, url_img, parent, settings, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        # Constantes
        self.parent = parent
        self.settings = settings

        # Abrimos la imagen
        img = Image.open(str(self.settings.get_path()) + f"assets/images/{url_img}")
        img.thumbnail((24, 24), Image.Resampling.LANCZOS)

        self.image = ImageTk.PhotoImage(img)

        # Estilos
        self.config(bg=self.parent.cget("bg"), image=self.image, width=35, height=35)
