from tkinter import messagebox

class MessageHelper:
    def info(self, title, message):
        messagebox.showinfo(title, message)

    def error(self, title, message):
        messagebox.showerror(title, message)

