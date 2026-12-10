from core.storage import Storage

storage = Storage()

storage.save_result(
    "phishing",
    {
        "score": 15,
        "total": 15,
        "percentage": 100
    }
)

print("Histórico:")
print(storage.get_history("phishing"))

print("\nMelhor desempenho:")
print(storage.get_best_score("phishing"))