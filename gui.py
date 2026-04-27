from tkinter import *
import random
# Importing your drawing functions from the other file
import draw 

# Global choices list
moves = ["Stone", "Paper", "Scissors"]

def play_round(user_move):
    comp_move = random.choice(moves)
    
    # Logic to decide the winner
    if user_move == comp_move:
        outcome = "IT'S A DRAW! 🤝"
    elif (user_move == "Stone" and comp_move == "Scissors") or \
        (user_move == "Paper" and comp_move == "Stone") or \
        (user_move == "Scissors" and comp_move == "Paper"):
        outcome = "YOU WIN! 🎉"
    else:
        outcome = "CPU WINS! 🤖"

    # Update the labels
    status_label.config(text=f"Result: {outcome}")
    info_label.config(text=f"You chose {user_move} | CPU chose {comp_move}")
    
    # Update the drawings on the canvases
    draw.ui_drawings[user_move](user_canvas)
    draw.ui_drawings[comp_move](comp_canvas)

# --- UI Setup ---
root = Tk()
root.title("CSE Game: Stone Paper Scissors")
root.geometry("450x400") # Set a nice fixed size

# Title at the top
title = Label(root, text="Stone Paper Scissors", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Frame for the Game Screen (the drawings)
screen_frame = Frame(root)
screen_frame.pack(pady=10)

user_canvas = Canvas(screen_frame, width=130, height=130, bg="white", highlightthickness=1)
user_canvas.pack(side="left", padx=20)

vs_label = Label(screen_frame, text="VS", font=("Arial", 14, "bold"))
vs_label.pack(side="left")

comp_canvas = Canvas(screen_frame, width=130, height=130, bg="white", highlightthickness=1)
comp_canvas.pack(side="left", padx=20)

# Initialize canvases with question marks
draw.draw_question(user_canvas)
draw.draw_question(comp_canvas)

# Results Display
status_label = Label(root, text="Make your move!", font=("Arial", 12, "italic"))
status_label.pack()

info_label = Label(root, text="", font=("Arial", 10))
info_label.pack(pady=5)

# Buttons Frame
btn_frame = Frame(root)
btn_frame.pack(pady=20)

Button(btn_frame, text="Stone", width=10, command=lambda: play_round("Stone")).pack(side="left", padx=5)
Button(btn_frame, text="Paper", width=10, command=lambda: play_round("Paper")).pack(side="left", padx=5)
Button(btn_frame, text="Scissors", width=10, command=lambda: play_round("Scissors")).pack(side="left", padx=5)

root.mainloop()