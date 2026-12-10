import customtkinter as ctk

from core.phishing import PhishingSimulator
from core.storage import Storage

from core.config import (
    BACKGROUND_COLOR,
    CARD_COLOR,
    BORDER_COLOR,
    PRIMARY_COLOR,
    ACCENT_COLOR,
    TEXT_COLOR,
    SECONDARY_TEXT_COLOR,
    SUCCESS_COLOR,
    ERROR_COLOR,
    FONT_FAMILY,
    CORNER_RADIUS
)

class PhishingPage(ctk.CTkScrollableFrame):

    def __init__(self, master, navigation_callback):
        super().__init__(
            master,
            fg_color=BACKGROUND_COLOR,
            corner_radius=0
        )

        self._parent_canvas.configure(yscrollincrement=10)

        self.navigation_callback = navigation_callback
        self.simulator = PhishingSimulator()
        self.storage = Storage()

        self.create_widgets()
        self.load_scenario()

    def create_widgets(self):
        self.container = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=650
        )

        self.container.pack(pady=30, padx=20)

        self.back_button = ctk.CTkButton(
            self.container,
            text="← Voltar ao início",
            fg_color="transparent",
            hover_color=BORDER_COLOR,
            text_color=SECONDARY_TEXT_COLOR,
            width=130,
            command=lambda: self.navigation_callback("Início")
        )
        self.back_button.pack(anchor="w", pady=(0, 20))

        self.title_label = ctk.CTkLabel(
            self.container,
            text="Phishing Simulator",
            font=(FONT_FAMILY, 30, "bold"),
            text_color=TEXT_COLOR
        )
        self.title_label.pack(anchor="w")

        self.description_label = ctk.CTkLabel(
            self.container,
            text="Analise a mensagem e identifique possíveis tentativas de phishing.",
            font=(FONT_FAMILY, 14),
            text_color=SECONDARY_TEXT_COLOR,
            wraplength=600
        )
        self.description_label.pack(anchor="w", pady=(5, 25))

        self.status_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        self.status_frame.pack(fill="x")

        self.scenario_label = ctk.CTkLabel(
            self.status_frame,
            text="",
            text_color=SECONDARY_TEXT_COLOR,
            font=(FONT_FAMILY, 14)
        )
        self.scenario_label.pack(side="left")

        self.score_label = ctk.CTkLabel(
            self.status_frame,
            text="",
            text_color=ACCENT_COLOR,
            font=(FONT_FAMILY, 14, "bold")
        )
        self.score_label.pack(side="right")

        self.progress_bar = ctk.CTkProgressBar(
            self.container,
            height=8,
            fg_color=BORDER_COLOR,
            progress_color=PRIMARY_COLOR
        )
        self.progress_bar.pack(fill="x", pady=(5, 25))
        self.progress_bar.set(0)

        self.message_card = ctk.CTkFrame(
            self.container,
            fg_color=CARD_COLOR,
            corner_radius=CORNER_RADIUS,
            border_width=1,
            border_color=BORDER_COLOR
        )
        self.message_card.pack(fill="x", pady=(0, 25))

        self.type_label = ctk.CTkLabel(
            self.message_card,
            text="",
            font=(FONT_FAMILY, 18, "bold"),
            text_color=ACCENT_COLOR
        )
        self.type_label.pack(anchor="w", padx=20, pady=(20, 10))

        self.sender_label = ctk.CTkLabel(
            self.message_card,
            text="",
            font=(FONT_FAMILY, 14),
            text_color=SECONDARY_TEXT_COLOR,
            wraplength=560,
            justify="left"
        )        
        self.sender_label.pack(anchor="w", padx=20)

        self.subject_label = ctk.CTkLabel(
            self.message_card,
            text="",
            font=(FONT_FAMILY, 16, "bold"),
            text_color=TEXT_COLOR,
            wraplength=560,
            justify="left"
        )
        self.subject_label.pack(anchor="w", padx=20, pady=10)

        self.message_label = ctk.CTkLabel(
            self.message_card,
            text="",
            font=(FONT_FAMILY, 15),
            text_color=TEXT_COLOR,
            wraplength=560,
            justify="left"
        )
        self.message_label.pack(anchor="w", padx=20, pady=(10, 25))

        self.question_label = ctk.CTkLabel(
            self.container,
            text="Como você classificaria essa mensagem?",
            font=(FONT_FAMILY, 18, "bold"),
            text_color=TEXT_COLOR
        )
        self.question_label.pack(pady=(0, 15))

        self.answer_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        self.answer_frame.pack(fill="x")

        self.legitimate_button = ctk.CTkButton(
            self.answer_frame,
            text="Legítima",
            fg_color="transparent",
            border_width=1,
            border_color=SUCCESS_COLOR,
            text_color=SUCCESS_COLOR,
            hover_color=BORDER_COLOR,
            height=45,
            font=(FONT_FAMILY, 16, "bold"),
            command=lambda: self.submit_answer(False)
        )
        self.legitimate_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 5)
        )

        self.phishing_button = ctk.CTkButton(
            self.answer_frame,
            text="Phishing",
            fg_color="transparent",
            border_width=1,
            border_color=ERROR_COLOR,
            text_color=ERROR_COLOR,
            hover_color=BORDER_COLOR,
            height=45,
            font=(FONT_FAMILY, 16, "bold"),
            command=lambda: self.submit_answer(True)
        )
        self. phishing_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(5, 0)
        )

        self.feedback_frame = ctk.CTkFrame(
            self.container,
            fg_color=CARD_COLOR,
            corner_radius=CORNER_RADIUS,
            border_width=1,
            border_color=BORDER_COLOR
        )

        self.feedback_title = ctk.CTkLabel(
            self.feedback_frame,
            text="",
            font=(FONT_FAMILY, 18, "bold")
        )
        self.feedback_title.pack(anchor="w", padx=20, pady=(20, 10))

        self.feedback_text = ctk.CTkLabel(
            self.feedback_frame,
            text="",
            font=(FONT_FAMILY, 14),
            text_color=TEXT_COLOR,
            wraplength=560,
            justify="left"
        )
        self.feedback_text.pack(anchor="w", padx=20, pady=(0, 20))

        self.next_button = ctk.CTkButton(
            self.feedback_frame,
            text="Próximo cenário →",
            fg_color=PRIMARY_COLOR,
            height=40,
            font=(FONT_FAMILY, 14, "bold"),
            command=self.advance_scenario
        )
        self.next_button.pack(fill="x", padx=20, pady=(0, 20))

    def submit_answer(self, user_answer):
        is_correct = self.simulator.check_answer(user_answer)

        if is_correct is None:
            return

        scenario = self.simulator.get_current_scenario()

        if is_correct:
            self.feedback_title.configure(
                text="Resposta correta!",
                text_color=SUCCESS_COLOR
            )
        else: 
            self.feedback_title.configure(
                text="Resposta incorreta!",
                text_color=ERROR_COLOR
            )

        self.feedback_text.configure(
            text=scenario["explanation"]
        )

        self.score_label.configure(
            text=f"Pontuação: {self.simulator.score}"
        )

        self.legitimate_button.configure(state="disabled")
        self.phishing_button.configure(state="disabled")

        completed = self.simulator.current_index + 1
        total = self.simulator.get_total_scenarios()

        self.progress_bar.set(completed / total)

        if completed == total:
            self.next_button.configure(text="Ver resultado →")
        else:
            self.next_button.configure(text="Próximo cenário →")

        self.feedback_frame.pack(fill="x", pady=(20, 0))

    def load_scenario(self):
        scenario = self.simulator.get_current_scenario()

        current = self.simulator.current_index + 1
        total = self.simulator.get_total_scenarios()

        self.scenario_label.configure(
            text=f"Cenário {current} de {total}"
        )

        self.score_label.configure(
            text=f"Pontuação: {self.simulator.score}"
        )

        self.progress_bar.set(
            self.simulator.current_index / total
        )

        self.type_label.configure(
            text=scenario["type"]
        )

        self.sender_label.configure(
            text=f"Remetente: {scenario['sender']}"
        )

        self.subject_label.configure(
            text=f"Assunto: {scenario['subject']}"
        )

        self.message_label.configure(
            text=scenario["message"]
        )

        self.legitimate_button.configure(state="normal")
        self.phishing_button.configure(state="normal")

        self.feedback_frame.pack_forget()

    def advance_scenario(self):
        if not self.simulator.answered:
            return

        if self.simulator.next_scenario():
            self.load_scenario()
            self._parent_canvas.yview_moveto(0)
        else:
            self.show_result()

    def show_result(self):
        for widget in self.container.winfo_children():
            widget.destroy()

        score = self.simulator.score
        total = self.simulator.get_total_scenarios()
        percentage = self.simulator.get_percentage()

        self.storage.save_result(
            "phishing", 
            {
                "score": score,
                "total": total,
                "percentage": percentage
            }
        )

        self.result_title = ctk.CTkLabel(
            self.container,
            text="Simulação concluída!",
            font=(FONT_FAMILY, 30, "bold"),
            text_color=TEXT_COLOR
        )
        self.result_title.pack(pady=(20, 10))

        self.result_description = ctk.CTkLabel(
            self.container,
            text="Confira seu desempenho no Phishing Simulator.",
            font=(FONT_FAMILY, 14),
            text_color=SECONDARY_TEXT_COLOR
        )
        self.result_description.pack(pady=(0, 30))

        self.result_card = ctk.CTkFrame(
            self.container,
            fg_color=CARD_COLOR,
            corner_radius=CORNER_RADIUS,
            border_width=1,
            border_color=BORDER_COLOR
        )
        self.result_card.pack(fill="x", pady=(0, 25))

        self.percentage_label = ctk.CTkLabel(
            self.result_card,
            text=f"{percentage:.0f}%",
            font=(FONT_FAMILY, 60, "bold"),
            text_color=ACCENT_COLOR
        )
        self.percentage_label.pack(pady=(30, 5))

        self.result_score = ctk.CTkLabel(
            self.result_card,
            text=f"{score} de {total} respostas corretas",
            font=(FONT_FAMILY, 18),
            text_color=TEXT_COLOR
        )
        self.result_score.pack(pady=(0, 30))

        if percentage >= 80:
            feedback = "Muito bem! Continue praticando hábitos seguros."
        elif percentage >= 50:
            feedback = "Bom começo! Continue praticando para melhorar."
        else:
            feedback = "Continue estudando os sinais de phishing e tente novamente."

        self.final_feedback = ctk.CTkLabel(
            self.container,
            text=feedback,
            font=(FONT_FAMILY, 15),
            text_color=SECONDARY_TEXT_COLOR,
            wraplength=560
        )
        self.final_feedback.pack(pady=(0, 25))

        self.restart_button = ctk.CTkButton(
            self.container,
            text="Tentar novamente",
            fg_color=PRIMARY_COLOR,
            height=45,
            font=(FONT_FAMILY, 14, "bold"),
            command=lambda: self.navigation_callback("Phishing Simulator")
        )
        self.restart_button.pack(fill="x", pady=(0, 10))

        self.home_button = ctk.CTkButton(
            self.container,
            text="Voltar ao início",
            fg_color="transparent",
            border_width=1,
            border_color=BORDER_COLOR,
            hover_color=BORDER_COLOR,
            height=45,
            command=lambda: self.navigation_callback("Início")
        )
        self.home_button.pack(fill="x")

        self._parent_canvas.yview_moveto(0)

