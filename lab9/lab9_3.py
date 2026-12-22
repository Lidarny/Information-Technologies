import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

x = np.linspace(0, 11, 400)
y = 50 * 10**(-6) * (np.e)**(-21.71*x) * np.cos(1195.03*x)


fig, ax = plt.subplots(figsize=(8, 3))
ax.set_xlim(0, 20*(10**(-2)))
ax.set_ylim(-50*(10**(-6)), 50*(10**(-6)))
ax.plot(x, y, alpha=0.2)
dot, = ax.plot([], [], 'ro', ms=7)

ax.grid(True, linestyle='-', alpha=0.2)
ax.set_title("Выручка от лимонада")
ax.set_xlabel('Цена за стакан, x')
ax.set_ylabel('Выручка R(x)')

line, = ax.plot([], [], 'r-', marker='o', markersize=2, lw=2)

text = ax.text(0.2, 190, "", fontsize=12)

def update(frame):
    line.set_data(x[:frame+1], y[:frame+1])
    dot.set_data([x[frame]], [y[frame]], )
    text.set_text(f"цена = {x[frame]:.1f} выручка = {y[frame]:.1f}")
    if frame == peak_idx:
        ani.event_source.stop()
    return line, dot, text

ani = FuncAnimation(fig, update, frames=200, interval=40)
plt.show()
