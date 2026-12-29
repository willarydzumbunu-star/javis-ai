import tkinter as tk
from tkinter import ttk

class JarvisDashboard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("JARVIS AI")
        self.root.geometry("900x600")
        self.root.configure(bg="#07111f")

        title = tk.Label(
            self.root,
            text="J.A.R.V.I.S",
            font=("Arial", 32, "bold"),
            fg="#00bfff",
            bg="#07111f"
        )
        title.pack(pady=30)

        status = tk.Label(
            self.root,
            text="SYSTEM STATUS: ONLINE",
            font=("Arial", 14),
            fg="#00ffcc",
            bg="#07111f"
        )
        status.pack()

        self.output = tk.Label(
            self.root,
            text="Good evening, sir. How may I assist?",
            font=("Arial", 14),
            fg="white",
            bg="#07111f"
        )
        self.output.pack(pady=50)

        button = tk.Button(
            self.root,
            text="ACTIVATE JARVIS",
            font=("Arial", 14, "bold"),
            bg="#003b60",
            fg="white",
            command=self.activate
        )
        button.pack(pady=20)

        self.root.mainloop()

    def activate(self):
        self.output.config(
            text="JARVIS is ready for your commands."
        )

if __name__ == "__main__":
    JarvisDashboard()
