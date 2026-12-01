import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
import math

t = np.linspace(0, 27, 400)
T = 20 + 70 * (math.e**(-0.05*t))

fig, ax = plt.subplots(figsize=(8, 4))
ax.set_xlim(0, 27)
ax.set_ylim(0, 100)
ax.plot(t, T, alpha=0.2)
ax.axhline(40, ls='--', color='orange')
ax.axhline(20, ls='--', color='blue')

dot, = ax.plot([], [], 'ro', ms=7)

ax.grid(True, linestyle='-', alpha=0.2)
ax.set_title("Чай остывает по законку Ньютона")
ax.set_xlabel('Минуты')
ax.set_ylabel('Температура, с')

text_1 = ax.text(0.2, 41, "питьевая 40°C", fontsize=12, color="orange")
text_2 = ax.text(13, 21, "комнатная 20°C", fontsize=12, color="blue")

line, = ax.plot([], [], 'r-', marker='o', markersize=2, lw=2)

text = ax.text(0.2, 80, "", fontsize=12)

def update(frame):
    line.set_data(t[:frame+1], T[:frame+1])
    dot.set_data([t[frame]], [T[frame]], )
    text.set_text(f"t = {t[frame]:.1f} мин\nT = {T[frame]:.1f} °C")
    if T[frame] <= 40:
        ani.event_source.stop()
    return line, dot, text

ani = FuncAnimation(fig, update, frames=400, interval=40)
plt.show()
