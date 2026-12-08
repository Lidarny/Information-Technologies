import tkinter as tk

def set_red():
    root.configure(bg="red")

def set_yellow():
    root.configure(bg="yellow")

def set_green():
    root.configure(bg="green")

root = tk.Tk()
root.title("Светофор")
root.geometry("230x150")

button_1 = tk.Button(root,
                   text="Красный",
                   command=set_red
                   )
button_1.pack(pady=10)
##########################
button_2 = tk.Button(root,
                   text="Жёлтый",
                   command=set_yellow
                   )
button_2.pack(pady=10)
#########################
button_3 = tk.Button(root,
                   text="Зелёный",
                   command=set_green
                   )
button_3.pack(pady=10)

root.mainloop()