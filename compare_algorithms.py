"""
Comparison of Path Planning Algorithms
Compares Dijkstra's, A*, and D* algorithms on the same obstacle map
"""
import matplotlib.pyplot as plt
import time
from dijkstra import Dijkstra
from astar import AStar
# Note: D* implementation has different interface, so we'll run it separately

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
    
    return ox, oy


def compare_algorithms():
    """Compare all three algorithms"""
    # Setup
    sx, sy = 10.0, 10.0
    gx, gy = 50.0, 50.0
    ox, oy = setup_obstacles()
    
    print("="*60)
    print("PATH PLANNING ALGORITHMS COMPARISON")
    print("="*60)
    
    # Run multiple times for better accuracy
    num_runs = 5
    dijkstra_times = []
    astar_times = []
    
    # Dijkstra's Algorithm
    print("\n🔍 Running Dijkstra's Algorithm...")
    dijkstra = Dijkstra(ox, oy, 1.0)
    for i in range(num_runs):
        start_time = time.time()
        rx_dijkstra, ry_dijkstra, nodes_dijkstra = dijkstra.planning(sx, sy, gx, gy)
        dijkstra_times.append(time.time() - start_time)
    dijkstra_time = sum(dijkstra_times) / num_runs
    
    # A* Algorithm
    print("⭐ Running A* Algorithm...")
    astar = AStar(ox, oy, 1.0)
    for i in range(num_runs):
        start_time = time.time()
        rx_astar, ry_astar, nodes_astar = astar.planning(sx, sy, gx, gy)
        astar_times.append(time.time() - start_time)
    astar_time = sum(astar_times) / num_runs
    
    # Create subplots
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    # Dijkstra's visualization
    axes[0].plot(ox, oy, ".k", markersize=2)
    axes[0].plot(sx, sy, "og", markersize=10, label="Start")
    axes[0].plot(gx, gy, "xb", markersize=10, label="Goal")
    axes[0].plot(rx_dijkstra, ry_dijkstra, "-r", linewidth=2, label="Path")
    axes[0].set_title(f"Dijkstra's Algorithm\nTime: {dijkstra_time:.4f}s, Steps: {len(rx_dijkstra)}\nNodes explored: {nodes_dijkstra}")
    axes[0].grid(True, alpha=0.3)
    axes[0].axis("equal")
    axes[0].legend()
    
    # A* visualization
    # A* visualization
    axes[1].plot(ox, oy, ".k", markersize=2)
    axes[1].plot(sx, sy, "og", markersize=10, label="Start")
    axes[1].plot(gx, gy, "xb", markersize=10, label="Goal")
    axes[1].plot(rx_astar, ry_astar, "-r", linewidth=2, label="Path")
    axes[1].set_title(f"A* Algorithm\nTime: {astar_time:.4f}s, Steps: {len(rx_astar)}\nNodes explored: {nodes_astar}")
    axes[1].grid(True, alpha=0.3)
    axes[1].axis("equal")
    axes[1].legend()
    
    # D* Note
    axes[2].text(0.5, 0.5, "D* Algorithm\n\nRun dstar_fixed.py separately\n\n" + 
                "D* is designed for dynamic\nenvironments with changing\nobstacles", 
                ha='center', va='center', fontsize=12, transform=axes[2].transAxes)
    axes[2].set_title("D* Algorithm")
    axes[2].axis('off')
    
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
    print("="*60)
    print("\n💡 Grafik disimpan ke: algorithm_comparison.png")
    print("📊 Tekan tombol apapun pada window grafik untuk menutup...\n")
    
    plt.show()


if __name__ == '__main__':
    # Disable animation for comparison
    import dijkstra
    import astar
    dijkstra.show_animation = False
    astar.show_animation = False
    
    compare_algorithms()
