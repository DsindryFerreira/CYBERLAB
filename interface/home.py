import customtkinter as ctk

from interface.module_card import ModuleCard
from core.storage import Storage

from core.config import (
    BACKGROUND_COLOR,
    TEXT_COLOR,
    SECONDARY_TEXT_COLOR,
    ACCENT_COLOR,
    FONT_FAMILY,
    IMAGES_DIR
)

class Home(ctk.CTkScrollableFrame):

    def __init__(self, master, navigation_callback):
        super().__init__(
            master,
            fg_color=BACKGROUND_COLOR,
            corner_radius=0
        )

        self._parent_canvas.configure(yscrollincrement=10)

        self.storage = Storage()

        self.container = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=650
        )

        self.container.pack(pady=30)

        self.welcome_label = ctk.CTkLabel(
            self.container,
            text="Bem-vindo ao CYBERLAB",
            font=(FONT_FAMILY, 30, "bold"),
            text_color=TEXT_COLOR
        )

        self.welcome_label.pack(pady=(0, 10))

        self.description_label = ctk.CTkLabel(
            self.container,
            text="Seu laboratório de segurança digital.",
            font=(FONT_FAMILY, 16),
            text_color=SECONDARY_TEXT_COLOR
        )

        self.description_label.pack(pady=(0, 30))

        self.phishing_card = ModuleCard(
            self.container,
            title="Phishing Simulator",
            description="Aprenda a identificar mensagens fraudulentas e tentativas de phishing.",
            image_path=IMAGES_DIR / "phishing.png",
            progress=self.storage.get_best_score("phishing") / 100,
            command=lambda: navigation_callback("Phishing Simulator")
        )

        self.phishing_card.pack(
            fill="x",
            pady=(0, 20)
        )


        self.scam_card = ModuleCard(
            self.container,
            title="Scam Detector",
            description="Analise mensagens suspeitas e identifique possíveis sinais de golpes digitais.",
            image_path=IMAGES_DIR / "scam.png",
            command=lambda: navigation_callback("Scam Detector")
        )

        self.scam_card.pack(
            fill="x",
            pady=(0, 20)
        )

        self.password_card = ModuleCard(
            self.container,
            title="Password Lab",
            description="Avalie a força de senhas e aprenda boas práticas para proteger suas contas.",
            image_path=IMAGES_DIR / "password.png",
            command=lambda: navigation_callback("Password Lab")
        )

        self.password_card.pack(fill="x", pady=(0, 20))

        self.challenges_card = ModuleCard(
            self.container,
            title="Cyber Challenges",
            description="Teste seus conhecimentos em segurança digital através de desafios interativos.",
            image_path=IMAGES_DIR / "challenges.png",
            progress=self.storage.get_best_score("challenges") / 100,
            command=lambda: navigation_callback("Cyber Challenges")
        )

        self. challenges_card.pack(fill="x", pady=(0, 20))

        self.report_card = ModuleCard(
            self.container,
            title="Security Report",
            description="Acompanhe seu progresso, consulte seu desempenho e exporte relatórios.",
            image_path=IMAGES_DIR / "report.png",
            command=lambda: navigation_callback("Security Report")
        )

        self.report_card.pack(fill="x", pady=(0, 20))