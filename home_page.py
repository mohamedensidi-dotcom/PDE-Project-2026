import tkinter as tk
from tkinter import ttk
from style_config import StyleConfig
from message_helper import MessageHelper


class HomePage(tk.Frame):
    def __init__(self, parent, app):
        self.style = StyleConfig()
        super().__init__(parent, bg=self.style.bg_color)
        self.app = app
        self.msg = MessageHelper()

        top = tk.Frame(self, bg=self.style.card_color, height=60)
        top.pack(fill="x")
        tk.Label(top, text="My Trips", bg=self.style.card_color, fg=self.style.text_color,
                 font=self.style.font_title).pack(side="left", padx=20, pady=15)

        tk.Button(top, text="Add Trip", bg=self.style.btn_color, fg="white",
                  command=lambda: app.show("AddTripPage")).pack(side="right", padx=10, pady=12)
        tk.Button(top, text="Logout", bg="#d9534f", fg="white", command=self.logout).pack(side="right", pady=12)

        self.table = ttk.Treeview(self, columns=("id", "place", "country", "budget"), show="headings", height=18)
        self.table.heading("id", text="ID")
        self.table.heading("place", text="Place")
        self.table.heading("country", text="Country")
        self.table.heading("budget", text="Budget")
        self.table.column("id", width=60)
        self.table.column("place", width=220)
        self.table.column("country", width=220)
        self.table.column("budget", width=150)
        self.table.pack(fill="both", expand=True, padx=20, pady=20)

        down = tk.Frame(self, bg=self.style.bg_color)
        down.pack()
        tk.Button(down, text="Expenses", bg=self.style.btn_color, fg="white", command=self.open_money).pack(side="left",
                                                                                                            padx=8)

    def logout(self):
        self.app.session.logout()
        self.app.show("LoginPage")

    def refresh(self):
        for i in self.table.get_children():
            self.table.delete(i)
        rows = self.app.tripdb.all_trips(self.app.session.get_user())
        for row in rows:
            display_values = (row[0], row[2], row[3], row[4])
            self.table.insert("", "end", values=display_values)

    def open_money(self):
        item = self.table.selection()
        if item:
            tripid = self.table.item(item)["values"][0]
            self.app.pages["MoneyPage"].set_trip(tripid)
            self.app.show("MoneyPage")
        else:
            self.msg.error("Error", "Please select a trip first")