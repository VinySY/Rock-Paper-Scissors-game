from logic import get_cpu_choice, get_result, update_score
from display import show_result, show_score, show_history
from menu import show_menu

def main():
    score = {"you": 0, "cpu": 0, "draw": 0}
    rounds = []
    choice_map = {"1": "stone", "2": "paper", "3": "scissors"}

    while True:
        show_menu()
        choice = input("  Enter your choice: ").strip()

        if choice in choice_map:
            you = choice_map[choice]
            cpu = get_cpu_choice()
            result = get_result(you, cpu)
            update_score(score, result)
            rounds.append((you, cpu, result))
            show_result(you, cpu, result)
            show_score(score)

        elif choice == "4":
            show_history(rounds)

        elif choice == "5":
            print("\n  Thanks for playing! Final score:")
            show_score(score)
            break

        else:
            print("\n  Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()