
import tkinter as tk
from datetime import datetime

class JarvisDashboard:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("J.A.R.V.I.S")
        self.root.geometry("950x650")
        self.root.configure(bg="#07111f")

        self.title = tk.Label(
            self.root,
            text="J.A.R.V.I.S",
            font=("Arial", 36, "bold"),
            fg="#00bfff",
            bg="#07111f"
        )
        self.title.pack(pady=30)

        self.status = tk.Label(
            self.root,
            text="SYSTEM STATUS: ONLINE",
            fg="#00ffcc",
            bg="#07111f",
            font=("Arial", 15)
        )
        self.status.pack()

        self.clock = tk.Label(
            self.root,
            fg="white",
            bg="#07111f",
            font=("Arial", 18)
        )
        self.clock.pack(pady=20)

        self.output = tk.Label(
            self.root,
            text="GOOD EVENING, SIR.\nAWAITING YOUR COMMAND.",
            fg="white",
            bg="#07111f",
            font=("Arial", 16),
            justify="center"
        )
        self.output.pack(pady=40)

        self.button = tk.Button(
            self.root,
            text="ACTIVATE JARVIS",
            command=self.activate,
            bg="#003b60",
            fg="white",
            font=("Arial", 14, "bold"),
            padx=30,
            pady=15
        )
        self.button.pack()

        self.update_clock()
        self.root.mainloop()

    def activate(self):
        self.output.config(
            text="JARVIS READY.\nAWAITING INSTRUCTIONS."
        )

    def update_clock(self):
        now = datetime.now().strftime("%H:%M:%S")
        self.clock.config(text="LOCAL TIME: " + now)
        self.root.after(1000, self.update_clock)


if __name__ == "__main__":
    JarvisDashboard()
