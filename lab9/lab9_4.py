import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

S = np.linspace(2, 8, 400)
C = 12 / S
S_anim = np.linspace(8, 2, 300)

C_anim = 12 / S_anim

fig, ax = plt.subplots(figsize=(8, 3))
ax.set_xlim(0, 8.5)
ax.set_ylim(0, 7)
ax.grid(True, linestyle='-', alpha=0.2)
ax.plot(S, C, alpha=0.2, color='#642800')
ax.axvline(0, ls='--', color='red')
ax.set_title("Сколько кофе нужно, чтобы выжить")
ax.set_xlabel("Часы сна S")
ax.set_ylabel("Чашки кофе C(S)")

line, = ax.plot([], [], marker='', markersize=2, lw=2, color="#642800")
dot, = ax.plot([], [], 'o', ms=7)
text_asimptota = ax.text(0.1, 6.2, "S → 0:\nкофе → ∞", fontsize=8, color="red")
text = ax.text(5.4, 6.4, "", fontsize=12)

def update(frame):
    line.set_data(S_anim[:frame+1], C_anim[:frame+1])
    dot.set_data([S_anim[frame]], [C_anim[frame]], )
    current_sleep = S_anim[frame]
    if current_sleep > 4:
        dot.set_color('green')
    elif current_sleep > 2.4:
        dot.set_color('orange')
    else:
        dot.set_color('red')
    text.set_text(f"сон = {S_anim[frame]:.1f} ч   кофе = {C_anim[frame]:.1f}☕")
    return line, dot, text

ani = FuncAnimation(fig, update, frames=300, interval=30)
plt.show()
