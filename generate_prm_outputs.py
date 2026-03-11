"""
Generate simulation outputs for PRM Algorithm:
 - Static images (with and without extra obstacles)
 - Animation video (.mp4)
 - Animated GIF
"""
import math
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from scipy.spatial import KDTree

# ── Parameters ──────────────────────────────────────────────
N_SAMPLE = 500
N_KNN = 10
MAX_EDGE_LEN = 30.0
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ── Node ────────────────────────────────────────────────────
class Node:
    def __init__(self, x, y, cost, parent_index):
        self.x = x
        self.y = y
        self.cost = cost
        self.parent_index = parent_index


# ── Core PRM functions ──────────────────────────────────────
def is_collision(sx, sy, gx, gy, rr, obstacle_kd_tree):
    x, y = sx, sy
    dx, dy = gx - sx, gy - sy
    yaw = math.atan2(dy, dx)
    d = math.hypot(dx, dy)
    if d >= MAX_EDGE_LEN:
        return True
    n_step = round(d / rr)
    for _ in range(n_step):
        dist, _ = obstacle_kd_tree.query([x, y])
        if dist <= rr:
            return True
        x += rr * math.cos(yaw)
        y += rr * math.sin(yaw)
    dist, _ = obstacle_kd_tree.query([gx, gy])
    return dist <= rr


def generate_road_map(sample_x, sample_y, rr, obstacle_kd_tree):
    road_map = []
    n_sample = len(sample_x)
    sample_kd_tree = KDTree(np.vstack((sample_x, sample_y)).T)
    for i, (ix, iy) in enumerate(zip(sample_x, sample_y)):
        _, indexes = sample_kd_tree.query([ix, iy], k=n_sample)
        edge_id = []
        for ii in range(1, len(indexes)):
            nx, ny = sample_x[indexes[ii]], sample_y[indexes[ii]]
            if not is_collision(ix, iy, nx, ny, rr, obstacle_kd_tree):
                edge_id.append(indexes[ii])
            if len(edge_id) >= N_KNN:
                break
        road_map.append(edge_id)
    return road_map


def dijkstra_planning(sx, sy, gx, gy, road_map, sample_x, sample_y):
    start_node = Node(sx, sy, 0.0, -1)
    goal_node = Node(gx, gy, 0.0, -1)
    open_set, closed_set = dict(), dict()
    open_set[len(road_map) - 2] = start_node
    path_found = True
    while True:
        if not open_set:
            path_found = False
            break
        c_id = min(open_set, key=lambda o: open_set[o].cost)
        current = open_set[c_id]
        if c_id == (len(road_map) - 1):
            goal_node.parent_index = current.parent_index
            goal_node.cost = current.cost
            break
        del open_set[c_id]
        closed_set[c_id] = current
        for n_id in road_map[c_id]:
            dx = sample_x[n_id] - current.x
            dy = sample_y[n_id] - current.y
            node = Node(sample_x[n_id], sample_y[n_id],
                        current.cost + math.hypot(dx, dy), c_id)
            if n_id in closed_set:
                continue
            if n_id in open_set:
                if open_set[n_id].cost > node.cost:
                    open_set[n_id].cost = node.cost
                    open_set[n_id].parent_index = c_id
            else:
                open_set[n_id] = node
    if not path_found:
        return [], [], {}
    rx, ry = [goal_node.x], [goal_node.y]
    parent_index = goal_node.parent_index
    while parent_index != -1:
        n = closed_set[parent_index]
        rx.append(n.x)
        ry.append(n.y)
        parent_index = n.parent_index
    return rx, ry, closed_set


def sample_points(sx, sy, gx, gy, rr, ox, oy, obstacle_kd_tree, rng):
    max_x, max_y = max(ox), max(oy)
    min_x, min_y = min(ox), min(oy)
    sample_x, sample_y = [], []
    if rng is None:
        rng = np.random.default_rng()
    while len(sample_x) <= N_SAMPLE:
        tx = rng.random() * (max_x - min_x) + min_x
        ty = rng.random() * (max_y - min_y) + min_y
        dist, _ = obstacle_kd_tree.query([tx, ty])
        if dist >= rr:
            sample_x.append(tx)
            sample_y.append(ty)
    sample_x += [sx, gx]
    sample_y += [sy, gy]
    return sample_x, sample_y


# ── Obstacle builders ───────────────────────────────────────
def build_obstacles_base():
    ox, oy = [], []
    for i in range(-10, 60):
        ox.append(i);  oy.append(-10)
    for i in range(-10, 60):
        ox.append(60); oy.append(i)
    for i in range(-10, 61):
        ox.append(i);  oy.append(60)
    for i in range(-10, 61):
        ox.append(-10); oy.append(i)
    for i in range(-10, 40):
        ox.append(20); oy.append(i)
    for i in range(0, 40):
        ox.append(40); oy.append(60 - i)
    return ox, oy


def build_obstacles_extra():
    ox, oy = build_obstacles_base()
    for i in range(0, 21):
        ox.append(i); oy.append(30)
    for i in range(-10, 11):
        ox.append(i); oy.append(10)
    return ox, oy


# ── Animation frames collector ──────────────────────────────
def dijkstra_planning_with_frames(sx, sy, gx, gy, road_map,
                                   sample_x, sample_y):
    """Same as dijkstra_planning but records explored nodes per step."""
    start_node = Node(sx, sy, 0.0, -1)
    goal_node = Node(gx, gy, 0.0, -1)
    open_set, closed_set = dict(), dict()
    open_set[len(road_map) - 2] = start_node
    path_found = True
    explored_x, explored_y = [], []
    frames = []          # list of (explored_x copy, explored_y copy)

    while True:
        if not open_set:
            path_found = False
            break
        c_id = min(open_set, key=lambda o: open_set[o].cost)
        current = open_set[c_id]
        explored_x.append(current.x)
        explored_y.append(current.y)
        if len(explored_x) % 5 == 0:
            frames.append((list(explored_x), list(explored_y)))
        if c_id == (len(road_map) - 1):
            goal_node.parent_index = current.parent_index
            goal_node.cost = current.cost
            break
        del open_set[c_id]
        closed_set[c_id] = current
        for n_id in road_map[c_id]:
            dx = sample_x[n_id] - current.x
            dy = sample_y[n_id] - current.y
            node = Node(sample_x[n_id], sample_y[n_id],
                        current.cost + math.hypot(dx, dy), c_id)
            if n_id in closed_set:
                continue
            if n_id in open_set:
                if open_set[n_id].cost > node.cost:
                    open_set[n_id].cost = node.cost
                    open_set[n_id].parent_index = c_id
            else:
                open_set[n_id] = node

    if not path_found:
        return [], [], {}, frames

    rx, ry = [goal_node.x], [goal_node.y]
    parent_index = goal_node.parent_index
    while parent_index != -1:
        n = closed_set[parent_index]
        rx.append(n.x)
        ry.append(n.y)
        parent_index = n.parent_index

    # final frame with path
    frames.append((list(explored_x), list(explored_y), list(rx), list(ry)))
    return rx, ry, closed_set, frames


# ── Generate static image ────────────────────────────────────
def generate_static_image(label, ox, oy, sx, sy, gx, gy, robot_size,
                           filename, rng_seed=42):
    print(f"Generating static image: {filename}")
    rng = np.random.default_rng(rng_seed)
    obstacle_kd_tree = KDTree(np.vstack((ox, oy)).T)
    sample_x, sample_y = sample_points(sx, sy, gx, gy, robot_size,
                                        ox, oy, obstacle_kd_tree, rng)
    road_map = generate_road_map(sample_x, sample_y, robot_size,
                                  obstacle_kd_tree)
    rx, ry, _ = dijkstra_planning(sx, sy, gx, gy, road_map, sample_x, sample_y)
    assert rx, "Cannot find path"

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.plot(ox, oy, ".k", markersize=3, label="Obstacle")
    ax.plot(sample_x, sample_y, ".b", markersize=2, alpha=0.3,
            label="Sample Points")
    ax.plot(sx, sy, "^r", markersize=12, label="Start")
    ax.plot(gx, gy, "^c", markersize=12, label="Goal")
    ax.plot(rx, ry, "-r", linewidth=2, label="Path")
    ax.set_title(f"PRM Algorithm — {label}", fontsize=14, fontweight='bold')
    ax.set_xlabel("X [m]")
    ax.set_ylabel("Y [m]")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(True)
    ax.set_aspect("equal")
    fig.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, filename), dpi=150)
    plt.close(fig)
    print(f"  Saved: {os.path.join(OUTPUT_DIR, filename)}")
    return rx, ry, sample_x, sample_y, road_map


# ── Generate animation (video + GIF) ────────────────────────
def generate_animation(label, ox, oy, sx, sy, gx, gy, robot_size,
                        base_name, rng_seed=42):
    print(f"Generating animation: {base_name}")
    rng = np.random.default_rng(rng_seed)
    obstacle_kd_tree = KDTree(np.vstack((ox, oy)).T)
    sample_x, sample_y = sample_points(sx, sy, gx, gy, robot_size,
                                        ox, oy, obstacle_kd_tree, rng)
    road_map = generate_road_map(sample_x, sample_y, robot_size,
                                  obstacle_kd_tree)
    rx, ry, _, frames = dijkstra_planning_with_frames(
        sx, sy, gx, gy, road_map, sample_x, sample_y)
    assert rx, "Cannot find path"

    fig, ax = plt.subplots(figsize=(8, 8))

    def draw_base():
        ax.cla()
        ax.plot(ox, oy, ".k", markersize=3)
        ax.plot(sample_x, sample_y, ".b", markersize=2, alpha=0.25)
        ax.plot(sx, sy, "^r", markersize=12, label="Start")
        ax.plot(gx, gy, "^c", markersize=12, label="Goal")
        ax.set_title(f"PRM Algorithm — {label}", fontsize=13,
                     fontweight='bold')
        ax.set_xlabel("X [m]")
        ax.set_ylabel("Y [m]")
        ax.grid(True)
        ax.set_aspect("equal")
        ax.set_xlim(min(ox) - 2, max(ox) + 2)
        ax.set_ylim(min(oy) - 2, max(oy) + 2)

    def animate(i):
        frame = frames[i]
        draw_base()
        ex, ey = frame[0], frame[1]
        ax.plot(ex, ey, "xg", markersize=4, alpha=0.6, label="Explored")
        if len(frame) == 4:          # final frame includes path
            ax.plot(frame[2], frame[3], "-r", linewidth=2.5, label="Path")
        ax.legend(loc="upper left", fontsize=9)

    ani = animation.FuncAnimation(fig, animate, frames=len(frames),
                                   interval=80, repeat=False)

    # ── Save MP4 ────────────────────────────────────────────
    mp4_path = os.path.join(OUTPUT_DIR, base_name + ".mp4")
    try:
        writer_mp4 = animation.FFMpegWriter(fps=15, bitrate=1200)
        ani.save(mp4_path, writer=writer_mp4)
        print(f"  Saved video: {mp4_path}")
    except Exception as e:
        print(f"  Warning: ffmpeg not available ({e}), skipping MP4.")

    # ── Save GIF ────────────────────────────────────────────
    gif_path = os.path.join(OUTPUT_DIR, base_name + ".gif")
    writer_gif = animation.PillowWriter(fps=12)
    ani.save(gif_path, writer=writer_gif)
    print(f"  Saved GIF : {gif_path}")

    plt.close(fig)


# ── Main ─────────────────────────────────────────────────────
def main():
    sx, sy = -5.0, -5.0
    gx, gy = 50.0, 50.0
    robot_size = 1.0

    # ── Base obstacles ───────────────────────────────────────
    ox_base, oy_base = build_obstacles_base()
    generate_static_image(
        label="Without Extra Obstacles",
        ox=ox_base, oy=oy_base,
        sx=sx, sy=sy, gx=gx, gy=gy,
        robot_size=robot_size,
        filename="prm_without_extra_obstacle.png"
    )
    generate_animation(
        label="Without Extra Obstacles",
        ox=ox_base, oy=oy_base,
        sx=sx, sy=sy, gx=gx, gy=gy,
        robot_size=robot_size,
        base_name="prm_without_extra_obstacle"
    )

    # ── Extra obstacles ──────────────────────────────────────
    ox_extra, oy_extra = build_obstacles_extra()
    generate_static_image(
        label="With Extra Obstacles",
        ox=ox_extra, oy=oy_extra,
        sx=sx, sy=sy, gx=gx, gy=gy,
        robot_size=robot_size,
        filename="prm_with_extra_obstacle.png"
    )
    generate_animation(
        label="With Extra Obstacles",
        ox=ox_extra, oy=oy_extra,
        sx=sx, sy=sy, gx=gx, gy=gy,
        robot_size=robot_size,
        base_name="prm_with_extra_obstacle"
    )

    print("\nAll outputs saved to:", os.path.abspath(OUTPUT_DIR))


if __name__ == '__main__':
    main()
