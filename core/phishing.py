import json
import random

from core.config import PHISHING_DATA_PATH

class PhishingSimulator:
    
    def __init__(self):
        self.scenarios = self.load_scenarios()
        random.shuffle(self.scenarios)
        
        self.current_index = 0
        self.score = 0
        self.answered = False

    def load_scenarios(self):
        with open(PHISHING_DATA_PATH, "r", encoding="utf-8") as file:
            return json.load(file)

    def get_current_scenario(self):
        return self.scenarios[self.current_index]

    def get_total_scenarios(self):
        return len(self.scenarios)

    def check_answer(self, user_answer):
        if self.answered:
            return None

        scenario = self.get_current_scenario()

        is_correct = user_answer == scenario["is_phishing"]

        if is_correct:
            self.score += 1

        self.answered = True

        return is_correct

    def next_scenario(self):
        if not self.answered:
            return False

        if self.current_index + 1 < self.get_total_scenarios():
            self.current_index += 1
            self.answered = False
            return True

        return False

    def get_percentage(self):
        total = self.get_total_scenarios()

        if total == 0:
            return 0

        return (self.score / total) * 100