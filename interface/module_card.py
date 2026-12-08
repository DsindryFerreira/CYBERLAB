import customtkinter as ctk

from PIL import Image

from core.config import (
    CARD_COLOR,
    BORDER_COLOR,
    PRIMARY_COLOR,
    TEXT_COLOR,
    SECONDARY_TEXT_COLOR,
    FONT_FAMILY,
    CORNER_RADIUS
)

class ModuleCard(ctk.CTkFrame):

    def __init__(self, master, title, description, image_path=None, progress=None, command=None):
        super().__init__(
            master,
            width=600,
            fg_color=CARD_COLOR,
            corner_radius=CORNER_RADIUS,
            border_width=1,
            border_color=BORDER_COLOR
        )

        if image_path is not None:
            self.card_image = ctk.CTkImage(
                light_image=Image.open(image_path),
                size=(540, 200)
            )

            self.image_label = ctk.CTkLabel(
                self,
                image=self.card_image,
                text=""
            )

            self.image_label.pack(
                padx=20,
                pady=(20, 0)
            )

        self.title_label = ctk.CTkLabel(
            self,
            text=title,
            font=(FONT_FAMILY, 22, "bold"),
            text_color=TEXT_COLOR
        )

        self.title_label.pack(
            anchor="w",
            padx=20,
            pady=(20, 8)
        )

        self.description_label = ctk.CTkLabel(
            self,
            text=description,
            font=(FONT_FAMILY, 14),
            text_color=SECONDARY_TEXT_COLOR,
            wraplength=520,
            justify="left"
        )

        self.description_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 20)
        )

        if progress is not None:
            self.progress_label = ctk.CTkLabel(
                self,
                text=f"Progresso: {progress:.0%}",
                font=(FONT_FAMILY, 12),
                text_color=SECONDARY_TEXT_COLOR
            )

            self.progress_label.pack(
                anchor="w",
                padx=20
            )

            self.progress_bar = ctk.CTkProgressBar(
                self,
                height=8,
                fg_color=BORDER_COLOR,
                progress_color=PRIMARY_COLOR
            )

            self.progress_bar.pack(
                fill="x",
                padx=20,
                pady=(5, 20)
            )

            self.progress_bar.set(progress)

        self.acces_button = ctk.CTkButton(
            self,
            text="Acessar módulo",
            fg_color=PRIMARY_COLOR,
            font=(FONT_FAMILY, 14, "bold"),
            height=40,
            command=command
        )

        self.acces_button.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )