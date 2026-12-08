import customtkinter as ctk

from interface.app import CyberLabApp

def main():

    ctk.set_appearance_mode("dark")

    app = CyberLabApp()
    app.mainloop()

if __name__ == "__main__":
    main()
