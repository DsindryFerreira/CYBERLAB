import customtkinter as ctk

from core.config import (
    SIDEBAR_COLOR,
    BORDER_COLOR,
    TEXT_COLOR,
    ACCENT_COLOR,
    FONT_FAMILY,
    APP_NAME,
    APP_VERSION,
    SECONDARY_TEXT_COLOR
)

class Header(ctk.CTkFrame):
    
    def __init__(self, master, menu_callback):
        super().__init__(
            master,
            fg_color=SIDEBAR_COLOR,
            height=70,
            corner_radius=0
        )

        self.pack_propagate(False)

        self.menu_button = ctk.CTkButton(
            self,
            text="☰",
            width=45,
            height=40,
            fg_color="transparent",
            hover_color=BORDER_COLOR,
            text_color=TEXT_COLOR,
            font=(FONT_FAMILY, 24),
            corner_radius=8,
            command=menu_callback
        )

        self.menu_button.pack(side="left", padx=(20, 0))

        self.logo = ctk.CTkLabel(
            self,
            text=APP_NAME,
            font=(FONT_FAMILY, 24, "bold"),
            text_color=ACCENT_COLOR
        )

        self.logo.pack(side="left", padx=20)

        self.version_label = ctk.CTkLabel(
            self,
            text=f"v{APP_VERSION}",
            font=(FONT_FAMILY, 12),
            text_color=SECONDARY_TEXT_COLOR
        )

        self.version_label.pack(side="right", padx=20)

    



