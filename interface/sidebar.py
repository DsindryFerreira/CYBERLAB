import customtkinter as ctk

from core.config import (
    SIDEBAR_COLOR,
    SIDEBAR_WIDTH,
    BORDER_COLOR,
    TEXT_COLOR,
    ACCENT_COLOR,
    FONT_FAMILY
)

class Sidebar(ctk.CTkFrame):
    
    def __init__(self, master, navigation_callback):
        super().__init__(
            master,
            width=SIDEBAR_WIDTH,
            fg_color=SIDEBAR_COLOR,
            corner_radius=0
        )

        self.pack_propagate(False)

        self.menu_title = ctk.CTkLabel(
            self,
            text="NAVEGAÇÃO",
            font=(FONT_FAMILY, 12, "bold"),
            text_color=ACCENT_COLOR
        )

        self.menu_title.pack(
            anchor="w",
            padx=20,
            pady=(25, 15)
        )

        self.menu_itens =[
            "Início",
            "Phishing Simulator",
            "Scam Detector",
            "Cyber Challenges",
            "Security Report",
            "Sobre"
        ]

        for item in self.menu_itens:
            button = ctk.CTkButton(
                self,
                text=item,
                height=42,
                fg_color="transparent",
                hover_color=BORDER_COLOR,
                text_color=TEXT_COLOR,
                font=(FONT_FAMILY, 14),
                anchor="w",
                corner_radius=8,
                command=lambda page=item: navigation_callback(page)
            )

            button.pack(fill="x", padx=12, pady=4)
            