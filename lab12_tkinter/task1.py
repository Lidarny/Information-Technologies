import tkinter as tk
import random

phrases = ["Ты сегодня сделаешь что-то крутое!", "Сегодня — хороший день для чая.", "Твоя следующая оценка — 5!"]

def change_text():
    result = random.choice(phrases)
    text.config(text=result)

root = tk.Tk()
root.title("Случайное предсказание")
root.geometry("350x200")

text = tk.Label(root, text="Нажми на кнопку...", font=("Arial", 10))
text.pack(pady=20)

button = tk.Button(root,
                   text="Скажи мне что-нибудь",
                   command=change_text
                   )
button.pack(pady=35)

root.mainloop()