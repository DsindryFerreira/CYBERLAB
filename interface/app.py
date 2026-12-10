import customtkinter as ctk

from interface.header import Header
from interface.sidebar import Sidebar
from interface.home import Home
from interface.phishing_page import PhishingPage

from core.config import (
    APP_NAME,
    WINDOWN_WIDTH,
    WINDOWN_HEIGHT,
    MIN_WIDTH,
    MIN_HEIGHT,
    BACKGROUND_COLOR
)

class CyberLabApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry(f"{WINDOWN_WIDTH}x{WINDOWN_HEIGHT}")
        self.minsize(MIN_WIDTH, MIN_HEIGHT)
        self.configure(fg_color=BACKGROUND_COLOR)

        self.header = Header(self, self.toggle_sidebar)
        self.header.pack(fill="x")

        self.sidebar = Sidebar(self, self.show_page)
        self.sidebar_visible = False

        self.content_frame = ctk.CTkFrame(
            self,
            fg_color=BACKGROUND_COLOR, 
            corner_radius=0
        )

        self.content_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.show_page("Início")

    def toggle_sidebar(self):
        if self.sidebar_visible:
            self.sidebar.pack_forget()
            self.sidebar_visible = False
        else:
            self.sidebar.pack(
                side="left",
                fill="y",
                before=self.content_frame
            )
            self.sidebar_visible = True

    def show_page(self, page_name):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        if page_name == "Início":
            self.home = Home(self.content_frame, self.show_page)
            self.home.pack(fill="both", expand=True)

        elif page_name == "Phishing Simulator":
            self.phishing_page = PhishingPage(
                self.content_frame,
                self.show_page
            )

            self.phishing_page.pack(
                fill="both",
                expand=True
            )

        else:
            self.page_label = ctk.CTkLabel(
                self.content_frame,
                text=page_name,
                font=("Segoe UI", 28, "bold")
            )

            self.page_label.pack(pady=40)