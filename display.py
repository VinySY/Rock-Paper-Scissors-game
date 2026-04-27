def show_result(user_pick, comp_pick, outcome):
    # Print the picks and who won to the console
    print(f"\nYour Choice: {user_pick}")
    print(f"Computer Choice: {comp_pick}")
    print("-" * 25)
    
    if outcome == "win":
        print(">>> RESULT: YOU WON! 🎉")
    elif outcome == "lose":
        print(">>> RESULT: CPU WON! 🤖")
    else:
        print(">>> RESULT: IT'S A TIE!")

def show_score(score_dict):
    # Simple score display
    u = score_dict['you']
    c = score_dict['cpu']
    d = score_dict['draw']
    print(f"\nSCOREBOARD | Player: {u} | CPU: {c} | Ties: {d}")
    print("=" * 35)

def show_history(history_list):
    if not history_list:
        print("\nNo games played yet.")
        return
        
    print("\n--- Match History ---")
    # Manual loop index is very common for student projects
    count = 1
    for move in history_list:
        # move is (user, cpu, result)
        print(f"R{count}: You({move[0]}) vs CPU({move[1]}) -> {move[2]}")
        count += 1
    print("-" * 35)