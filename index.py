import tkinter as tk
import random

def play(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    if user_choice == computer_choice:
        result.set("Tie!")
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result.set("You win!")
    else:
        result.set("I win!")

window = tk.Tk()
window.title("Rock Paper Scissors")

result = tk.StringVar()

for choice in ["Rock", "Paper", "Scissors"]:
    tk.Button(window, text=choice, command=lambda c=choice: play(c)).pack(side="left", padx=10, pady=10)

tk.Label(window, textvariable=result, font=("Arial", 16)).pack(pady=20)

window.mainloop()
