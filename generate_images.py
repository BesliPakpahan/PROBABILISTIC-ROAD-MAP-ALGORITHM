"""
Headless image generator — runs all three algorithms and saves PNG results.
No display/GUI needed. Run with: python3 generate_images.py
"""
import matplotlib
matplotlib.use('Agg')  # Must be before importing pyplot
import matplotlib.pyplot as plt
import time, math, heapq
from sys import maxsize

# ── shared obstacle map ────────────────────────────────────────────────────────
def make_obstacles():
    ox, oy = [], []
    for i in range(-10, 60): ox.append(i);  oy.append(-10)
    for i in range(-10, 60): ox.append(60); oy.append(i)
    for i in range(-10, 61): ox.append(i);  oy.append(60)
    for i in range(-10, 61): ox.append(-10);oy.append(i)
    for i in range(-10, 40): ox.append(20); oy.append(i)
    for i in range(0,   40): ox.append(40); oy.append(60 - i)
    for i in range(0,   21): ox.append(i);  oy.append(30)
    for i in range(-10, 11): ox.append(i);  oy.append(10)
    return ox, oy

ox, oy = make_obstacles()
sx, sy = -5.0, -5.0
gx, gy = 50.0, 50.0

# ── Dijkstra ───────────────────────────────────────────────────────────────────
import dijkstra as _dijk
_dijk.show_animation = False
t0 = time.time()
dijk = _dijk.Dijkstra(ox, oy, 1.0)
rx_d, ry_d, n_d = dijk.planning(sx, sy, gx, gy)
t_d = time.time() - t0
print(f"Dijkstra  : {t_d:.4f}s  steps={len(rx_d)}  nodes={n_d}")

fig, ax = plt.subplots(figsize=(8, 8))
ax.plot(ox, oy, ".k", markersize=2)
ax.plot(sx, sy, "og", markersize=10, label="Start")
ax.plot(gx, gy, "xb", markersize=10, label="Goal")
ax.plot(rx_d, ry_d, "-r", linewidth=2, label="Path")
ax.set_title(f"Dijkstra's Algorithm\nTime: {t_d:.4f}s  Steps: {len(rx_d)}  Nodes: {n_d}")
ax.grid(True, alpha=0.3); ax.axis("equal"); ax.legend()
fig.tight_layout()
fig.savefig("dijkstra_result.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print("  -> dijkstra_result.png saved")

# ── A* ─────────────────────────────────────────────────────────────────────────
import astar as _astar
_astar.show_animation = False
t0 = time.time()
a = _astar.AStar(ox, oy, 1.0)
rx_a, ry_a, n_a = a.planning(sx, sy, gx, gy)
t_a = time.time() - t0
print(f"A*        : {t_a:.4f}s  steps={len(rx_a)}  nodes={n_a}")

fig, ax = plt.subplots(figsize=(8, 8))
ax.plot(ox, oy, ".k", markersize=2)
ax.plot(sx, sy, "og", markersize=10, label="Start")
ax.plot(gx, gy, "xb", markersize=10, label="Goal")
ax.plot(rx_a, ry_a, "-r", linewidth=2, label="Path")
ax.set_title(f"A* Algorithm\nTime: {t_a:.4f}s  Steps: {len(rx_a)}  Nodes: {n_a}")
ax.grid(True, alpha=0.3); ax.axis("equal"); ax.legend()
fig.tight_layout()
fig.savefig("astar_result.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print("  -> astar_result.png saved")

# ── D* ─────────────────────────────────────────────────────────────────────────
import dstar as _dstar
_dstar.show_animation = False
OFFSET = 10  # shift all coords so negatives become positive for grid indexing
m = _dstar.Map(100, 100)
m.set_obstacle([(int(x)+OFFSET, int(y)+OFFSET) for x, y in zip(ox, oy)])
s_state = m.map[int(sx)+OFFSET][int(sy)+OFFSET]
e_state = m.map[int(gx)+OFFSET][int(gy)+OFFSET]
obj = _dstar.Dstar(m)
t0 = time.time()
rx_ds, ry_ds = obj.run(s_state, e_state)
t_ds = time.time() - t0
rx_ds_real = [x - OFFSET for x in rx_ds]
ry_ds_real = [y - OFFSET for y in ry_ds]
print(f"D*        : {t_ds:.4f}s  steps={len(rx_ds)}")

fig, ax = plt.subplots(figsize=(8, 8))
ax.plot(ox, oy, ".k", markersize=2)
ax.plot(sx, sy, "og", markersize=10, label="Start")
ax.plot(gx, gy, "xb", markersize=10, label="Goal")
ax.plot(rx_ds_real, ry_ds_real, "-r", linewidth=2, label="Path")
ax.set_title(f"D* Algorithm\nTime: {t_ds:.4f}s  Steps: {len(rx_ds)}")
ax.grid(True, alpha=0.3); ax.axis("equal"); ax.legend()
fig.tight_layout()
fig.savefig("dstar_result.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print("  -> dstar_result.png saved")

# ── Comparison ─────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(18, 7))

def draw(ax, obs_x, obs_y, rx, ry, start, goal, title):
    ax.plot(obs_x, obs_y, ".k", markersize=2)
    ax.plot(start[0], start[1], "og", markersize=10, label="Start")
    ax.plot(goal[0], goal[1], "xb", markersize=10, label="Goal")
    ax.plot(rx, ry, "-r", linewidth=2, label="Path")
    ax.set_title(title); ax.grid(True, alpha=0.3); ax.axis("equal"); ax.legend()

draw(axes[0], ox, oy, rx_d, ry_d, (sx,sy), (gx,gy),
     f"Dijkstra's Algorithm\nTime: {t_d:.4f}s  Steps: {len(rx_d)}\nNodes: {n_d}")
draw(axes[1], ox, oy, rx_a, ry_a, (sx,sy), (gx,gy),
     f"A* Algorithm\nTime: {t_a:.4f}s  Steps: {len(rx_a)}\nNodes: {n_a}")
draw(axes[2], ox, oy, rx_ds_real, ry_ds_real, (sx,sy), (gx,gy),
     f"D* Algorithm\nTime: {t_ds:.4f}s  Steps: {len(rx_ds)}")

fig.suptitle("Path Planning Algorithms Comparison", fontsize=14, fontweight='bold')
fig.tight_layout()
fig.savefig("algorithm_comparison.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print("  -> algorithm_comparison.png saved")
print("\nAll images generated successfully.")
