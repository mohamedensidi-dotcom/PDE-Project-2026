import tkinter as tk

class TitleLabel(tk.Label):
    def __init__(self, parent, text, style_config):
        super().__init__(
            parent,
            text=text,
            bg=style_config.card_color,
            fg=style_config.text_color,
            font=style_config.font_title
        )

class PrimaryButton(tk.Button):
    def __init__(self, parent, text, command, style_config):
        super().__init__(
            parent,
            text=text,
            bg=style_config.btn_color,
            fg="white",
            command=command
        )