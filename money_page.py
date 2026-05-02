import tkinter as tk
from tkinter import ttk
from style_config import StyleConfig
from message_helper import MessageHelper


# Class 14
class MoneyPage(tk.Frame):
    def __init__(self, parent, app):
        self.style = StyleConfig()
        super().__init__(parent, bg=self.style.bg_color)
        self.app = app
        self.msg = MessageHelper()
        self.tripid = 0

        top = tk.Frame(self, bg=self.style.card_color, height=60)
        top.pack(fill="x")
        tk.Label(top, text="Trip Expenses", bg=self.style.card_color, fg=self.style.text_color,
                 font=self.style.font_title).pack(side="left", padx=20, pady=15)
        tk.Button(top, text="Back", bg=self.style.btn_color, fg="white", command=lambda: app.show("HomePage")).pack(
            side="right", padx=15, pady=12)

        box = tk.Frame(self, bg=self.style.bg_color)
        box.pack(pady=15)

        name_frame = tk.Frame(box, bg=self.style.bg_color)
        name_frame.pack(side="left", padx=5)
        tk.Label(name_frame, text="Expense Name:", bg=self.style.bg_color, fg=self.style.text_color).pack(anchor="w")
        self.name = tk.Entry(name_frame, width=25)
        self.name.pack()

        amount_frame = tk.Frame(box, bg=self.style.bg_color)
        amount_frame.pack(side="left", padx=5)
        tk.Label(amount_frame, text="Amount:", bg=self.style.bg_color, fg=self.style.text_color).pack(anchor="w")
        self.amount = tk.Entry(amount_frame, width=15)
        self.amount.pack()

        tk.Button(box, text="Add", bg=self.style.btn_color, fg="white", command=self.save).pack(side="left", padx=5,
                                                                                                pady=(15, 0))

        self.table = ttk.Treeview(self, columns=("id", "name", "amount"), show="headings", height=15)
        self.table.heading("id", text="ID")
        self.table.heading("name", text="Name")
        self.table.heading("amount", text="Amount")
        self.table.column("id", width=60)
        self.table.column("name", width=300)
        self.table.column("amount", width=180)
        self.table.pack(fill="both", expand=True, padx=20, pady=20)

    def set_trip(self, tripid):
        self.tripid = tripid
        self.refresh()

    def save(self):
        name = self.name.get().strip()
        amount = self.amount.get().strip()
        if not name:
            self.msg.error("Error", "Please enter an expense name")
            return
        try:
            float(amount)
        except ValueError:
            self.msg.error("Error", "Amount must be a number")
            return

        self.app.moneydb.add(self.tripid, name, amount)
        self.name.delete(0, tk.END)
        self.amount.delete(0, tk.END)
        self.refresh()

    def refresh(self):
        for i in self.table.get_children():
            self.table.delete(i)
        rows = self.app.moneydb.cur.execute("SELECT * FROM money WHERE tripid=?", (self.tripid,)).fetchall()
        for row in rows:
            display_values = (row[0], row[2], row[3])
            self.table.insert("", "end", values=display_values)