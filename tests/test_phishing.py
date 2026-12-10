from core.phishing import PhishingSimulator

simulator = PhishingSimulator()

total = simulator.get_total_scenarios()

for i in range(total):
    scenario = simulator.get_current_scenario()

    simulator.check_answer(scenario["is_phishing"])
    simulator.next_scenario()

assert simulator.score == total
assert simulator.get_percentage() == 100

print("Total de cenários:", total)
print("Pontuação:", simulator.score)
print("Aproveitamento:", simulator.get_percentage(), "%")
print("Teste concluído com sucesso!")