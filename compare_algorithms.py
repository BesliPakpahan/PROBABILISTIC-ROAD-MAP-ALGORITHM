"""
Comparison of Path Planning Algorithms
Compares Dijkstra's, A*, and D* algorithms on the same obstacle map
"""
import matplotlib.pyplot as plt
import time
import threading
from dijkstra import Dijkstra
from astar import AStar
from dstar import Map, Dstar

def setup_obstacles():
    """Create the same obstacle map as Figure 5-3"""
    ox, oy = [], []
    
    # Boundary obstacles
    for i in range(-10, 60):
        ox.append(i)
        oy.append(-10)
    for i in range(-10, 60):
        ox.append(60)
        oy.append(i)
    for i in range(-10, 61):
        ox.append(i)
        oy.append(60)
    for i in range(-10, 61):
        ox.append(-10)
        oy.append(i)
    
    # Internal obstacles
    for i in range(-10, 40):
        ox.append(20)
        oy.append(i)
    for i in range(0, 40):
        ox.append(40)
        oy.append(60 - i)
    
    # Obstacle tambahan
    for i in range(0, 21):
        ox.append(i)
        oy.append(30)
    for i in range(-10, 11):
        ox.append(i)
        oy.append(10)
    
    return ox, oy


def compare_algorithms():
    """Compare all three algorithms"""
    sx, sy = -5.0, -5.0
    gx, gy = 50.0, 50.0
    ox, oy = setup_obstacles()

    # D* uses integer grid (no negative coords).
    # Apply +10 offset so real (-5,-5) → grid (5,5) and real (50,50) → grid (60,60)
    DSTAR_OFFSET = 10
    dstar_sx, dstar_sy = int(-5 + DSTAR_OFFSET), int(-5 + DSTAR_OFFSET)  # = (5,5)
    dstar_gx, dstar_gy = int(50 + DSTAR_OFFSET), int(50 + DSTAR_OFFSET)  # = (60,60)

    print("="*60)
    print("PATH PLANNING ALGORITHMS COMPARISON")
    print("="*60)

    # Show window immediately with obstacle map and "Running..." placeholders
    plt.ion()
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    for ax, title in zip(axes, ["Dijkstra's Algorithm", "A* Algorithm", "D* Algorithm"]):
        ax.plot(ox, oy, ".k", markersize=2)
        ax.set_title(f"{title}\nRunning...")
        ax.grid(True, alpha=0.3)
        ax.axis("equal")
    plt.tight_layout()
    plt.show()
    plt.pause(0.1)

    num_runs = 5

    # Dijkstra's Algorithm
    print("\n🔍 Running Dijkstra's Algorithm...")
    dijkstra = Dijkstra(ox, oy, 1.0)
    dijkstra_times = []
    for _ in range(num_runs):
        t = time.time()
        rx_dijkstra, ry_dijkstra, nodes_dijkstra = dijkstra.planning(sx, sy, gx, gy)
        dijkstra_times.append(time.time() - t)
    dijkstra_time = sum(dijkstra_times) / num_runs

    axes[0].clear()
    axes[0].plot(ox, oy, ".k", markersize=2)
    axes[0].plot(sx, sy, "og", markersize=10, label="Start")
    axes[0].plot(gx, gy, "xb", markersize=10, label="Goal")
    axes[0].plot(rx_dijkstra, ry_dijkstra, "-r", linewidth=2, label="Path")
    axes[0].set_title(f"Dijkstra's Algorithm\nTime: {dijkstra_time:.4f}s, Steps: {len(rx_dijkstra)}\nNodes explored: {nodes_dijkstra}")
    axes[0].grid(True, alpha=0.3)
    axes[0].axis("equal")
    axes[0].legend()
    plt.pause(0.1)

    # A* Algorithm
    print("⭐ Running A* Algorithm...")
    astar = AStar(ox, oy, 1.0)
    astar_times = []
    for _ in range(num_runs):
        t = time.time()
        rx_astar, ry_astar, nodes_astar = astar.planning(sx, sy, gx, gy)
        astar_times.append(time.time() - t)
    astar_time = sum(astar_times) / num_runs

    axes[1].clear()
    axes[1].plot(ox, oy, ".k", markersize=2)
    axes[1].plot(sx, sy, "og", markersize=10, label="Start")
    axes[1].plot(gx, gy, "xb", markersize=10, label="Goal")
    axes[1].plot(rx_astar, ry_astar, "-r", linewidth=2, label="Path")
    axes[1].set_title(f"A* Algorithm\nTime: {astar_time:.4f}s, Steps: {len(rx_astar)}\nNodes explored: {nodes_astar}")
    axes[1].grid(True, alpha=0.3)
    axes[1].axis("equal")
    axes[1].legend()
    plt.pause(0.1)

    # D* Algorithm — run in background thread so GUI stays responsive
    print("🌟 Running D* Algorithm...")
    dstar_result = {'rx': [], 'ry': [], 'time': 0}
    dstar_error = [None]

    def run_dstar():
        try:
            m = Map(100, 100)
            # Shift all obstacle coords by +DSTAR_OFFSET so real space maps to grid space
            shifted_obs = [(int(x) + DSTAR_OFFSET, int(y) + DSTAR_OFFSET)
                           for x, y in zip(ox, oy)]
            m.set_obstacle(shifted_obs)
            s_state = m.map[dstar_sx][dstar_sy]
            e_state = m.map[dstar_gx][dstar_gy]
            obj = Dstar(m)
            t0 = time.time()
            rx_d, ry_d = obj.run(s_state, e_state)
            dstar_result['rx'] = rx_d
            dstar_result['ry'] = ry_d
            dstar_result['time'] = time.time() - t0
        except Exception as e:
            dstar_error[0] = str(e)

    dstar_thread = threading.Thread(target=run_dstar, daemon=True)
    dstar_thread.start()

    dots = 0
    while dstar_thread.is_alive():
        dots = (dots % 3) + 1
        axes[2].set_title(f"D* Algorithm\nComputing{'.' * dots}")
        plt.pause(0.5)

    dstar_thread.join()

    rx_dstar = dstar_result['rx']
    ry_dstar = dstar_result['ry']
    dstar_time = dstar_result['time']

    axes[2].clear()
    axes[2].plot(ox, oy, ".k", markersize=2)
    axes[2].plot(-5, -5, "og", markersize=10, label="Start")
    axes[2].plot(50, 50, "xb", markersize=10, label="Goal")
    if rx_dstar:
        # Convert grid indices back to real coordinates
        rx_dstar_real = [x - DSTAR_OFFSET for x in rx_dstar]
        ry_dstar_real = [y - DSTAR_OFFSET for y in ry_dstar]
        axes[2].plot(rx_dstar_real, ry_dstar_real, "-r", linewidth=2, label="Path")
    axes[2].set_title(f"D* Algorithm\nTime: {dstar_time:.4f}s, Steps: {len(rx_dstar)}")
    axes[2].grid(True, alpha=0.3)
    axes[2].axis("equal")
    axes[2].legend()
    plt.pause(0.1)

    plt.ioff()
    plt.tight_layout()
    plt.savefig("algorithm_comparison.png", dpi=300, bbox_inches='tight')
    
    # Print comparison results
    print("\n" + "="*60)
    print("COMPARISON RESULTS")
    print("="*60)
    print(f"\n📊 Dijkstra's Algorithm:")
    print(f"   ⏱️  Average Time: {dijkstra_time:.4f}s (over {num_runs} runs)")
    print(f"   📏 Path Length: {len(rx_dijkstra)} steps")
    print(f"   🔍 Nodes Explored: {nodes_dijkstra}")
    
    print(f"\n⭐ A* Algorithm:")
    print(f"   ⏱️  Average Time: {astar_time:.4f}s (over {num_runs} runs)")
    print(f"   📏 Path Length: {len(rx_astar)} steps")
    print(f"   🔍 Nodes Explored: {nodes_astar}")
    
    print(f"\n📈 Performance Comparison:")
    if astar_time < dijkstra_time:
        speedup = dijkstra_time / astar_time
        print(f"   ✅ A* is {speedup:.2f}x FASTER than Dijkstra's")
    else:
        slowdown = astar_time / dijkstra_time
        print(f"   ⚠️  A* is {slowdown:.2f}x SLOWER than Dijkstra's")
        print(f"   💡 This might be due to:")
        print(f"      - Small problem size")
        print(f"      - Heuristic overhead")
        print(f"      - System load variation")
    
    efficiency = (1 - nodes_astar/nodes_dijkstra) * 100
    print(f"   🎯 A* explored {efficiency:.1f}% fewer nodes")

    print(f"\n🌟 D* Algorithm:")
    print(f"   ⏱️  Time: {dstar_time:.4f}s (1 run)")
    print(f"   📏 Path Length: {len(rx_dstar)} steps")
    print("="*60)
    print("\n💡 Grafik disimpan ke: algorithm_comparison.png")
    print("📊 Tekan tombol apapun pada window grafik untuk menutup...\n")
    
    plt.show()


if __name__ == '__main__':
    # Disable animation for comparison
    import dijkstra
    import astar
    import dstar as dstar_module
    dijkstra.show_animation = False
    astar.show_animation = False
    dstar_module.show_animation = False
    
    compare_algorithms()
