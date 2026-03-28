import tkinter as tk
from tkinter import messagebox
import random

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Puzzle Game")
        self.root.geometry("400x500")

        # Game Variables
        self.emojis = ['🍎', '🍎', '🍌', '🍌', '🍇', '🍇', '🍓', '🍓', 
                       '🍒', '🍒', '🍍', '🍍', '🥝', '🥝', '🍉', '🍉']
        random.shuffle(self.emojis)

        self.buttons = []
        self.first_click = None
        self.pairs_found = 0
        self.time_left = 30

        # UI Setup
        self.label_timer = tk.Label(root, text=f"Time Left: {self.time_left}s", font=("Arial", 14))
        self.label_timer.pack(pady=10)

        self.frame = tk.Frame(root)
        self.frame.pack()

        # Create 4x4 Grid
        for i in range(4):
            row = []
            for j in range(4):
                btn = tk.Button(self.frame, text="?", font=("Arial", 20), width=4, height=2,
                                command=lambda r=i, c=j: self.handle_click(r, c))
                btn.grid(row=i, column=j, padx=5, pady=5)
                row.append(btn)
            self.buttons.append(row)

        self.update_timer()

    def handle_click(self, r, c):
        btn = self.buttons[r][c]
        
        if btn["text"] != "?" or (self.first_click and self.first_click == (r, c)):
            return

        index = r * 4 + c
        btn.config(text=self.emojis[index], state="disabled", disabledforeground="black")

        if self.first_click is None:
            self.first_click = (r, c)
        else:
            r1, c1 = self.first_click
            self.root.after(500, lambda: self.check_match(r, c, r1, c1))
            self.first_click = None

    def check_match(self, r2, c2, r1, c1):
        idx1 = r1 * 4 + c1
        idx2 = r2 * 4 + c2

        if self.emojis[idx1] == self.emojis[idx2]:
            self.pairs_found += 1
            if self.pairs_found == 8:
                messagebox.showinfo("Victory!", "Well done! You matched all pairs.")
                self.root.destroy()
        else:
            # If not match, hide them again
            self.buttons[r1][c1].config(text="?", state="normal")
            self.buttons[r2][c2].config(text="?", state="normal")

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.label_timer.config(text=f"Time Left: {self.time_left}s")
            self.root.after(1000, self.update_timer)
        else:
            messagebox.showwarning("Time Up!", "Game Over! You ran out of time.")
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()