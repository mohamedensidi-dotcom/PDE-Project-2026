import tkinter as tk
from user_db import UserDB
from trip_db import TripDB
from money_db import MoneyDB
from user_session import UserSession
from login_page import LoginPage
from register_page import RegisterPage
from home_page import HomePage
from add_trip_page import AddTripPage
from money_page import MoneyPage


class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Travel Planner System")
        self.root.geometry("900x600")

        self.userdb = UserDB()
        self.tripdb = TripDB()
        self.moneydb = MoneyDB()
        self.session = UserSession()

        self.userdb.create()
        self.tripdb.create()
        self.moneydb.create()

        self.pages = {}
        for PageClass in (LoginPage, RegisterPage, HomePage, AddTripPage, MoneyPage):
            page = PageClass(root, self)
            self.pages[PageClass.__name__] = page
            page.place(x=0, y=0, relwidth=1, relheight=1)

        self.show("LoginPage")

    def show(self, name):
        self.pages[name].tkraise()
        if hasattr(self.pages[name], "refresh"):
            self.pages[name].refresh()


if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()