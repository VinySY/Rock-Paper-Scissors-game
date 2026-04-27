import random

choices = ["stone", "paper", "scissors"]

def get_cpu_choice():
    return random.choice(choices)

def get_result(you, cpu):
    if you == cpu:
        return "draw"
    wins = [("stone", "scissors"), ("paper", "stone"), ("scissors", "paper")]
    return "win" if (you, cpu) in wins else "lose"

def update_score(score, result):
    if result == "win":
        score["you"] += 1
    elif result == "lose":
        score["cpu"] += 1
    else:
        score["draw"] += 1
    return score