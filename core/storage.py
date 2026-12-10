import json
from datetime import datetime

from core.config import PROGRESS_DATA_PATH

class Storage:
    
    def __init__(self):
        self.file_path = PROGRESS_DATA_PATH
        self.initialize_file()

    def initialize_file(self):
        if not self.file_path.exists():
            initial_data = {
                "phishing": [],
                "scam": [],
                "password": [],
                "challenges": []
            }
            self.save_data(initial_data)

    def load_data(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def save_data(self, data):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    def save_result(self, module, result):
        data = self.load_data()

        result["date"] = datetime.now().isoformat(
            timespec="seconds"
        )

        data[module].append(result)

        self.save_data(data)

    def get_history(self, module):
        data = self.load_data()

        return data.get(module, [])

    def get_best_score(self, module):
        history = self.get_history(module)

        if not history:
            return 0

        return max(
            result["percentage"]
            for result in history
        )