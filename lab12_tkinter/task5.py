import tkinter as tk
import random

success = [1, 0, 0, 0]
random.shuffle(success)

success_1 = success[0]
success_2 = success[1]
success_3 = success[2]
success_4 = success[3]


def button_1_func():
    if success_1 == 1:
        text.config(text="Поздравляем! Ты нашёл секрет!")
    else:
        text.config(text="Попробуй ещё")

def button_2_func():
    if success_2 == 1:
        text.config(text="Поздравляем! Ты нашёл секрет!")
    else:
        text.config(text="Попробуй ещё")

def button_3_func():
    if success_3 == 1:
        text.config(text="Поздравляем! Ты нашёл секрет!")
    else:
        text.config(text="Попробуй ещё")

def button_4_func():
    if success_4 == 1:
        text.config(text="Поздравляем! Ты нашёл секрет!")
    else:
        text.config(text="Попробуй ещё")


root = tk.Tk()

root.geometry("250x300")

text = tk.Label(root, text="", font=("Arial", 10))
text.pack(pady=20)

button_1 = tk.Button(root,
                     text="Нажми",
                     command=button_1_func
                     )
button_1.pack(pady=10)
#####################################
button_2 = tk.Button(root,
                     text="Нажми",
                     command=button_2_func
                     )
button_2.pack(pady=10)
#####################################
button_3 = tk.Button(root,
                     text="Нажми",
                     command=button_3_func
                     )
button_3.pack(pady=10)
######################################
button_4 = tk.Button(root,
                     text="Нажми",
                     command=button_4_func
                     )
button_4.pack(pady=10)
#######################################
root.mainloop()
