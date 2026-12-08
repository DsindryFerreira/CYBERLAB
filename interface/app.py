import customtkinter as ctk

from interface.header import Header
from interface.sidebar import Sidebar
from interface.home import Home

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

        self.sidebar = Sidebar(self)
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

        self.home = Home(self.content_frame)

        self.home.pack(fill="both", expand=True)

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