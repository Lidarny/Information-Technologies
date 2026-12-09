import tkinter as tk

cnt=1

def counter_to_7():
    global cnt
    if cnt<7:
        cnt+=1
    else:
        text.config(text="Ты настойчив! Вот тебе сюрприз: ты победил!")


root = tk.Tk()

root.geometry("300x150")

text = tk.Label(root, text="", font=("Arial", 10))
text.pack(pady=20)

button_1 = tk.Button(root,
                   text="Запустить",
                   command=counter_to_7
                   )
button_1.pack(pady=10)

root.mainloop()