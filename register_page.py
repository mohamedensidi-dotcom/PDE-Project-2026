import tkinter as tk
from style_config import StyleConfig
from message_helper import MessageHelper


class RegisterPage(tk.Frame):
    def __init__(self, parent, app):
        self.style = StyleConfig()
        super().__init__(parent, bg=self.style.bg_color)
        self.app = app
        self.msg = MessageHelper()

        box = tk.Frame(self, bg=self.style.card_color, padx=30, pady=30)
        box.pack(expand=True)

        tk.Label(box, text="Register", bg=self.style.card_color, fg=self.style.text_color,
                 font=self.style.font_title).pack(pady=10)

        tk.Label(box, text="Username:", bg=self.style.card_color, fg=self.style.text_color).pack(pady=(5, 0),
                                                                                                 anchor="w")
        self.u = tk.Entry(box, width=25)
        self.u.pack(pady=(0, 5))

        tk.Label(box, text="Password:", bg=self.style.card_color, fg=self.style.text_color).pack(pady=(5, 0),
                                                                                                 anchor="w")
        self.p = tk.Entry(box, width=25, show="*")
        self.p.pack(pady=(0, 5))

        tk.Button(box, text="Create", bg=self.style.btn_color, fg="white", command=self.save).pack(fill="x", pady=8)
        tk.Button(box, text="Back", bg=self.style.card_color, fg="white", command=lambda: app.show("LoginPage")).pack(
            fill="x")

    def save(self):
        if not self.u.get() or not self.p.get():
            self.msg.error("Error", "Please fill in all fields")
            return

        self.app.userdb.add(self.u.get(), self.p.get())
        self.msg.info("Done", "Account created successfully")
        self.u.delete(0, tk.END)
        self.p.delete(0, tk.END)
        self.app.show("LoginPage")