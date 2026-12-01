import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

def to_h_and_min(min):
    hour = int(min // 60)
    mins = int(min % 60)
    return hour, mins

t_stop = 20 * np.log2(1000)
t = np.linspace(0, t_stop, 400)
N = 2 ** (t / 20)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 6))

ax1.axhline(1000, ls='--', color='red')

ax1.set_xlim(0, 200)
ax1.set_ylim(0, 1200)
ax1.grid(True, linestyle='-', alpha=0.2)
ax1.plot(t, N, alpha=0.2, color="green")

ax1.set_title("Обычная шкала: «незаметно → БУМ!»")
ax1.set_xlabel("Минуты")
ax1.set_ylabel("Бактерий")

line_1, = ax1.plot([], [], marker='', markersize=2, lw=2, color="green")
dot_1, = ax1.plot([], [],"o", ms=7, color="green")
text_1 = ax1.text(5, 1100, "", fontsize=12)

ax2.set_title("Лог-шкала: ровная прямая")
ax2.set_xlabel("Минуты")
ax2.set_ylabel("Бактерий (log)")

ax2.set_yscale('log')

ax2.axhline(1000, ls='--', color='red')

ax2.set_xlim(0, 200)
ax2.set_ylim(1, 1200)
ax2.grid(True, linestyle='-', alpha=0.2)
ax2.plot(t, N, alpha=0.2, color="green")

line_2, = ax2.plot([], [], marker='', markersize=2, lw=2, color="green")
dot_2, = ax2.plot([], [],"o", ms=7, color="green")
text_2 = ax2.text(0, 600, "", fontsize=12)

last_frame = 400

def update(frame):
    n = frame + 1
    line_1.set_data(t[:n], N[:n])
    dot_1.set_data([t[n-1]], [N[n-1]], )
    text_1.set_text(f"t = {t[frame]:.1f} мин\nN = {N[frame]:.1f}")
    line_2.set_data(t[:n], N[:n])
    dot_2.set_data([t[n-1]], [N[n-1]], )
    text_2.set_text(f"t = {t[frame]:.1f} мин\nN = {N[frame]:.1f}")
    if frame == last_frame-1:
        h, m = to_h_and_min(t[frame])
        ax1.set_title(f"ГОТОВО: {t[frame]:.0f} мин = {h} ч {m} мин")
        ax2.set_title(f"ГОТОВО: {t[frame]:.0f} мин = {h} ч {m} мин")
        ani.event_source.stop()
        dot_1.set_color('red')
        dot_2.set_color('red')

    return line_1, dot_1, text_1, line_2, dot_2, text_2

ani = FuncAnimation(fig, update, frames=last_frame, interval=30)
plt.show()