import customtkinter as ctk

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
