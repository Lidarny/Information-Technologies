import tkinter as tk
import random
from datetime import datetime

player_name = ""
total_rounds = 0
current_round = 1
player_score = 0
comp_score = 0

choices = ["Камень", "Ножницы", "Бумага"]

def start_game():
    global player_name, total_rounds, current_round, player_score, comp_score
    player_name = entry_name.get().strip()
    rounds_str = entry_rounds.get().strip()
    if not player_name:
        lbl_error.config(text="Введите имя!")
        return
    if not rounds_str.isdigit() or int(rounds_str) <= 0:
        lbl_error.config(text="Введите целое число раундов больше 0!")
        return
    total_rounds = int(rounds_str)
    current_round = 1
    player_score = 0
    comp_score = 0
    frame_start.pack_forget()
    frame_game.pack(fill="both", expand=True)
    update_score_display()

def play(player_choice):
    global player_score, comp_score, current_round
    comp_choice = random.choice(choices)
    result_text = f"Вы: {player_choice} | Компьютер: {comp_choice}\n"
    if player_choice == comp_choice:
        result_text += "Ничья!"
    elif (player_choice == "Камень" and comp_choice == "Ножницы") or \
            (player_choice == "Ножницы" and comp_choice == "Бумага") or \
            (player_choice == "Бумага" and comp_choice == "Камень"):
        player_score += 1
        result_text += "Вы выиграли раунд!"
    else:
        comp_score += 1
        result_text += "Компьютер выиграл раунд!"
    lbl_round_result.config(text=result_text)
    update_score_display()
    current_round += 1
    if current_round > total_rounds:
        end_game()

def update_score_display():
    lbl_score.config(text=f"Счет: {player_name} {player_score} — {comp_score} Компьютер")
    lbl_round_info.config(text=f"Раунд {current_round} из {total_rounds}")

def end_game():
    if player_score > comp_score:
        final_text = f"Игра окончена! Победил {player_name}!"
    elif comp_score > player_score:
        final_text = "Игра окончена! Победил Компьютер!"
    else:
        final_text = "Игра окончена! Ничья!"
    for btn in buttons:
        btn.config(state="disabled")
    lbl_round_result.config(text=final_text, fg="blue")
    save_to_file(final_text)

def save_to_file(final_text):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("game_results.txt", "a", encoding="utf-8") as file:
        file.write(
            f"[{time_now}] Игрок: {player_name} | Раундов: {total_rounds} | Счет: {player_score}-{comp_score} | Итог: {final_text}\n")

root = tk.Tk()
root.title("Камень, Ножницы, Бумага")
root.geometry("400x350")

frame_start = tk.Frame(root)
frame_start.pack(fill="both", expand=True, pady=20)
tk.Label(frame_start, text="Добро пожаловать в игру!", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(frame_start, text="Ваше имя:").pack()
entry_name = tk.Entry(frame_start, width=20)
entry_name.pack(pady=5)
tk.Label(frame_start, text="Сколько раундов играем?").pack()
entry_rounds = tk.Entry(frame_start, width=10)
entry_rounds.pack(pady=5)
lbl_error = tk.Label(frame_start, text="", fg="red")
lbl_error.pack()
tk.Button(frame_start, text="Начать игру", command=start_game, bg="lightgreen").pack(pady=15)

frame_game = tk.Frame(root)
lbl_score = tk.Label(frame_game, text="Счет: 0 — 0", font=("Arial", 12, "bold"))
lbl_score.pack(pady=5)
lbl_round_info = tk.Label(frame_game, text="Раунд 1 из 3", font=("Arial", 10))
lbl_round_info.pack(pady=5)

frame_buttons = tk.Frame(frame_game)
frame_buttons.pack(pady=10)

buttons = []
for choice in choices:
    btn = tk.Button(frame_buttons, text=choice, width=10, command=lambda c=choice: play(c))
    btn.pack(side="left", padx=5)
    buttons.append(btn)

lbl_round_result = tk.Label(frame_game, text="Сделайте выбор...", font=("Arial", 11))
lbl_round_result.pack(pady=20)

root.mainloop()