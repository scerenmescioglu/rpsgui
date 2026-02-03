import tkinter as tk
import random

CHOICES = ["Rock", "Paper", "Scissors"]


def determine_winner(p1, p2):
    if p1 == p2:
        return "Draw"

    # Rock beats Scissors, Scissors beats Paper, Paper beats Rock
    if p1 == "Rock":
        return "Player" if p2 == "Scissors" else "Computer"
    if p1 == "Paper":
        return "Player" if p2 == "Rock" else "Computer"
    if p1 == "Scissors":
        return "Player" if p2 == "Paper" else "Computer"


class RPSGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Rock Paper Scissors")

        self.player_score = 0
        self.computer_score = 0

        self.result_label = tk.Label(master, text="Make your move!", font=(None, 14))
        self.result_label.pack(pady=8)

        self.choice_frame = tk.Frame(master)
        self.choice_frame.pack(pady=6)

        for choice in CHOICES:
            btn = tk.Button(self.choice_frame, text=choice, width=10,
                            command=lambda c=choice: self.play(c))
            btn.pack(side=tk.LEFT, padx=6)

        self.info_label = tk.Label(master, text="", font=(None, 12))
        self.info_label.pack(pady=6)

        self.score_label = tk.Label(master, text=self._score_text())
        self.score_label.pack(pady=6)

        self.control_frame = tk.Frame(master)
        self.control_frame.pack(pady=10)

        reset_btn = tk.Button(self.control_frame, text="Reset", command=self.reset_scores)
        reset_btn.pack(side=tk.LEFT, padx=6)
        quit_btn = tk.Button(self.control_frame, text="Quit", command=master.quit)
        quit_btn.pack(side=tk.LEFT, padx=6)

    def _score_text(self):
        return f"Player: {self.player_score}    Computer: {self.computer_score}"

    def play(self, player_choice):
        computer_choice = random.choice(CHOICES)
        winner = determine_winner(player_choice, computer_choice)

        if winner == "Draw":
            self.result_label.config(text=f"Both chose {player_choice}. It's a draw.")
        elif winner == "Player":
            self.player_score += 1
            self.result_label.config(text=f"You chose {player_choice}. Computer chose {computer_choice}. You win!")
        else:
            self.computer_score += 1
            self.result_label.config(text=f"You chose {player_choice}. Computer chose {computer_choice}. Computer wins.")

        self.info_label.config(text=f"Computer chose: {computer_choice}")
        self.score_label.config(text=self._score_text())

    def reset_scores(self):
        self.player_score = 0
        self.computer_score = 0
        self.result_label.config(text="Make your move!")
        self.info_label.config(text="")
        self.score_label.config(text=self._score_text())


if __name__ == "__main__":
    root = tk.Tk()
    app = RPSGame(root)
    root.mainloop()
