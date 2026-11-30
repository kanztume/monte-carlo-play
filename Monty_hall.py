import random
import matplotlib.pyplot as plt

N = 10000  # 試行回数
stay_wins = 0
switch_wins = 0
Monty Hall
trials = []
stay_rates = []
switch_rates = []

for i in range(1, N + 1):
    prize_door = random.randint(0, 2)
    player_choice = random.randint(0, 2)

    available_doors = [d for d in [0, 1, 2] if d != prize_door and d != player_choice]
    host_opens = random.choice(available_doors)

    if player_choice == prize_door:
        stay_wins += 1

    switch_choice = [d for d in [0, 1, 2] if d != player_choice and d != host_opens][0]
    if switch_choice == prize_door:
        switch_wins += 1

    if i % 100 == 0:
        trials.append(i)
        stay_rates.append(stay_wins / i)
        switch_rates.append(switch_wins / i)

print(f"変更しない場合の勝率: {stay_wins / N:.4f}")
print(f"変更する場合の勝率  : {switch_wins / N:.4f}")

plt.figure(figsize=(8, 4))
plt.plot(trials, switch_rates, label="Switch", color="dodgerblue")
plt.plot(trials, stay_rates, label="Stay", color="tomato")
plt.xlabel("Trials")
plt.ylabel("Win Rate")
plt.title("Monty Hall Problem Simulation")
plt.ylim(0, 1)
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
