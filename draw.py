# This file handles drawing the hand signs on the canvas

def draw_question(c):
    c.delete("all")
    # Draw a simple circle with a question mark
    c.create_oval(20, 20, 110, 110, fill="lightgray", outline="gray", width=2)
    c.create_text(65, 70, text="?", font=("Arial", 40, "bold"), fill="gray")

def draw_stone(c):
    c.delete("all")
    # Base of the fist/stone
    c.create_oval(20, 40, 110, 100, fill="gray", outline="black", width=2)
    # Adding some simple lines to make it look like "knuckles"
    c.create_line(40, 40, 40, 60, fill="black", width=2)
    c.create_line(65, 40, 65, 60, fill="black", width=2)
    c.create_line(90, 40, 90, 60, fill="black", width=2)

def draw_paper(c):
    c.delete("all")
    # Just a simple rectangle for the palm
    c.create_rectangle(20, 40, 110, 110, fill="white", outline="black", width=2)
    # Drawing 4 fingers sticking up
    c.create_rectangle(25, 10, 40, 40, fill="white", outline="black", width=2)
    c.create_rectangle(45, 5, 60, 40, fill="white", outline="black", width=2)
    c.create_rectangle(65, 5, 80, 40, fill="white", outline="black", width=2)
    c.create_rectangle(85, 15, 100, 40, fill="white", outline="black", width=2)

def draw_scissors(c):
    c.delete("all")
    # Palm part
    c.create_rectangle(25, 50, 100, 100, fill="white", outline="black", width=2)
    # The two fingers for scissors (Index and Middle)
    c.create_rectangle(30, 10, 50, 50, fill="white", outline="black", width=2)
    c.create_rectangle(60, 10, 80, 50, fill="white", outline="black", width=2)
    # Decorative line to show the other fingers folded
    c.create_line(30, 70, 90, 70, fill="black", width=1)

# Helper dictionary to call these functions easily
ui_drawings = {
    "Stone": draw_stone,
    "Paper": draw_paper,
    "Scissors": draw_scissors
}