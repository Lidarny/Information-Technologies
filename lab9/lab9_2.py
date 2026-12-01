import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

frames_count = 300
steps_x = np.random.uniform(-1, 1, frames_count)
steps_y = np.random.uniform(-1, 1, frames_count)

x = np.insert(np.cumsum(steps_x), 0, 0)
y = np.insert(np.cumsum(steps_y), 0, 0)

fig, ax = plt.subplots(figsize=(6, 6))

ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)

line, = ax.plot([], [], 'b-', lw=2, alpha=0.7)
dot, = ax.plot([], [], 'ro', ms=7)

def update(frame):
    line.set_data(x[:frame + 1], y[:frame + 1])
    dot.set_data([x[frame]], [y[frame]])

    margin = 2
    ax.set_xlim(min(x[:frame + 1]) - margin, max(x[:frame + 1]) + margin)
    ax.set_ylim(min(y[:frame + 1]) - margin, max(y[:frame + 1]) + margin)

    return line, dot

ani = FuncAnimation(fig, update, frames=frames_count + 1, interval=30, blit=False)
plt.show()