import tkinter as tk
import random

def get_winner(user_choice, comp_choice):
    if user_choice == comp_choice:
        return "It's a tie!"
    elif (user_choice == "rock" and comp_choice == "scissors") or \
         (user_choice == "paper" and comp_choice == "rock") or \
         (user_choice == "scissors" and comp_choice == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def user_select(choice):
    comp_choice = random.choice(["rock", "paper", "scissors"])
    result = get_winner(choice, comp_choice)
    result_label.config(text=f"Your choice: {choice}\nComputer's choice: {comp_choice}\n{result}")

root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")

title_label = tk.Label(root, text="Rock, Paper, Scissors Game", font=("Arial", 16))
title_label.pack(pady=20)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

rock_btn = tk.Button(btn_frame, text="Rock", width=10, command=lambda: user_select("rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(btn_frame, text="Paper", width=10, command=lambda: user_select("paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(btn_frame, text="Scissors", width=10, command=lambda: user_select("scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

root.mainloop()