import tkinter as tk
from style_config import StyleConfig
from message_helper import MessageHelper


# Class 13
class AddTripPage(tk.Frame):
    def __init__(self, parent, app):
        self.style = StyleConfig()
        super().__init__(parent, bg=self.style.bg_color)
        self.app = app
        self.msg = MessageHelper()

        box = tk.Frame(self, bg=self.style.card_color, padx=30, pady=30)
        box.pack(expand=True)
        tk.Label(box, text="Add Trip", bg=self.style.card_color, fg=self.style.text_color,
                 font=self.style.font_title).pack(pady=10)

        tk.Label(box, text="Place:", bg=self.style.card_color, fg=self.style.text_color).pack(pady=(5, 0), anchor="w")
        self.place_entry = tk.Entry(box, width=30)
        self.place_entry.pack(pady=(0, 5))

        tk.Label(box, text="Country:", bg=self.style.card_color, fg=self.style.text_color).pack(pady=(5, 0), anchor="w")
        self.country = tk.Entry(box, width=30)
        self.country.pack(pady=(0, 5))

        tk.Label(box, text="Budget:", bg=self.style.card_color, fg=self.style.text_color).pack(pady=(5, 0), anchor="w")
        self.budget = tk.Entry(box, width=30)
        self.budget.pack(pady=(0, 5))

        tk.Button(box, text="Save", bg=self.style.btn_color, fg="white", command=self.save).pack(fill="x", pady=8)
        tk.Button(box, text="Back", bg=self.style.card_color, fg="white", command=lambda: app.show("HomePage")).pack(
            fill="x")

    def save(self):
        place = self.place_entry.get().strip()
        country = self.country.get().strip()
        budget = self.budget.get().strip()

        if not place or not country:
            self.msg.error("Error", "Please fill in all fields")
            return
        try:
            float(budget)
        except ValueError:
            self.msg.error("Error", "Budget must be a number")
            return

        self.app.tripdb.add_trip(self.app.session.get_user(), place, country, budget)
        self.place_entry.delete(0, tk.END)
        self.country.delete(0, tk.END)
        self.budget.delete(0, tk.END)
        self.app.show("HomePage")