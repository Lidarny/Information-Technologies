import tkinter as tk
import random

secret = random.randint(1, 100)

def check_guess():
    try:
        guess = int(entry.get())
    except ValueError:
        label.config(text="Введите число!")
        return

    if guess == secret:
        label.config(text="Ты угадал!")
    elif guess < secret:
        label.config(text="Больше!")
    else:
        label.config(text="Меньше!")

root = tk.Tk()
root.title("Угадай число")
root.geometry("300x200")

entry = tk.Entry(root, width=30)
entry.pack(pady=10)

button = tk.Button(root,
                   text="Угадать",
                   command=check_guess
                   )
button.pack(pady=25)

label = tk.Label(root, text="")
label.pack(pady=5)

root.mainloop()
