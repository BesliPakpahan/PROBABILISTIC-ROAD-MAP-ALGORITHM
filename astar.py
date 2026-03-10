"""
A* (A-Star) Algorithm
Informed search algorithm that uses heuristics to find optimal paths efficiently
"""
import math
import matplotlib.pyplot as plt
import heapq

show_animation = True


class Node:
    def __init__(self, x, y, cost=0, heuristic=0, parent=None):
        self.x = x
        self.y = y
        self.cost = cost  # g(n) - actual cost from start
        self.heuristic = heuristic  # h(n) - estimated cost to goal
        self.parent = parent
    
    @property
    def f(self):
        # f(n) = g(n) + h(n)
        return self.cost + self.heuristic
    
    def __lt__(self, other):
        return self.f < other.f
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __hash__(self):
        return hash((self.x, self.y))


class AStar:
    def __init__(self, ox, oy, resolution=1.0):
        self.resolution = resolution
        self.min_x = int(min(ox))
        self.min_y = int(min(oy))
        self.max_x = int(max(ox))
        self.max_y = int(max(oy))
        self.x_width = int((self.max_x - self.min_x) / self.resolution)
        self.y_width = int((self.max_y - self.min_y) / self.resolution)
        self.obstacle_map = [[False for _ in range(self.y_width)]
                            for _ in range(self.x_width)]
        
        for x, y in zip(ox, oy):
            ix = int((x - self.min_x) / self.resolution)
            iy = int((y - self.min_y) / self.resolution)
            if 0 <= ix < self.x_width and 0 <= iy < self.y_width:
                self.obstacle_map[ix][iy] = True
    
    def calc_index(self, node):
        return node.y * self.x_width + node.x
    
    def is_valid(self, node):
        if node.x < 0 or node.x >= self.x_width:
            return False
        if node.y < 0 or node.y >= self.y_width:
            return False
        if self.obstacle_map[node.x][node.y]:
            return False
        return True
    
    def calc_heuristic(self, x1, y1, x2, y2):
        # Euclidean distance heuristic
        return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
    
    def calc_distance(self, x1, y1, x2, y2):
        return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
    
    def get_neighbors(self, node):
        neighbors = []
        # 8-directional movement
        for dx, dy in [(-1, -1), (-1, 0), (-1, 1), 
                       (0, -1), (0, 1),
                       (1, -1), (1, 0), (1, 1)]:
            new_node = Node(node.x + dx, node.y + dy)
            if self.is_valid(new_node):
                neighbors.append(new_node)
        return neighbors
    
    def planning(self, sx, sy, gx, gy):
        start_node = Node(int((sx - self.min_x) / self.resolution),
                         int((sy - self.min_y) / self.resolution), 0, 0)
        goal_node = Node(int((gx - self.min_x) / self.resolution),
                        int((gy - self.min_y) / self.resolution))
        
        # Calculate heuristic for start node
        start_node.heuristic = self.calc_heuristic(
            start_node.x, start_node.y, goal_node.x, goal_node.y)
        
        open_set = []
        closed_set = {}
        heapq.heappush(open_set, start_node)
        visited = {self.calc_index(start_node): start_node}
        nodes_explored = 0
        
        while open_set:
            nodes_explored += 1
            current = heapq.heappop(open_set)
            
            if show_animation:
                plt.plot(current.x * self.resolution + self.min_x,
                        current.y * self.resolution + self.min_y, "xc")
                plt.pause(0.001)
            
            if current == goal_node:
                goal_node.parent = current.parent
                goal_node.cost = current.cost
                break
            
            closed_set[self.calc_index(current)] = current
            
            for neighbor in self.get_neighbors(current):
                neighbor_index = self.calc_index(neighbor)
                
                if neighbor_index in closed_set:
                    continue
                
                tentative_cost = current.cost + self.calc_distance(
                    current.x, current.y, neighbor.x, neighbor.y)
                
                if neighbor_index not in visited or tentative_cost < visited[neighbor_index].cost:
                    neighbor.cost = tentative_cost
                    neighbor.heuristic = self.calc_heuristic(
                        neighbor.x, neighbor.y, goal_node.x, goal_node.y)
                    neighbor.parent = current
                    visited[neighbor_index] = neighbor
                    heapq.heappush(open_set, neighbor)
        
        # Generate path
        rx, ry = [goal_node.x * self.resolution + self.min_x], \
                 [goal_node.y * self.resolution + self.min_y]
        parent = goal_node.parent
        while parent is not None:
            rx.append(parent.x * self.resolution + self.min_x)
            ry.append(parent.y * self.resolution + self.min_y)
            parent = parent.parent
        
        return rx, ry, nodes_explored


def main():
    # Start and goal position
    sx = -5.0
    sy = -5.0
    gx = 50.0
    gy = 50.0
    
    # Obstacle positions (same as Figure 5-3)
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
        oy.append(30.0)
    for i in range(-10, 11):
        ox.append(i)
        oy.append(10.0)
    
    if show_animation:
        plt.figure(figsize=(10, 8))
        plt.plot(ox, oy, ".k")
        plt.plot(sx, sy, "og", markersize=10, label="Start")
        plt.plot(gx, gy, "xb", markersize=10, label="Goal")
        plt.grid(True)
        plt.axis("equal")
        plt.legend()
        plt.title("A* Algorithm Path Planning")
    
    astar = AStar(ox, oy, 1.0)
    rx, ry, nodes = astar.planning(sx, sy, gx, gy)
    
    print(f"Path found! Length: {len(rx)} steps, Nodes explored: {nodes}")
    
    if show_animation:
        plt.plot(rx, ry, "-r", linewidth=2, label="A* Path")
        plt.legend()
        plt.savefig("astar_result.png", dpi=300, bbox_inches='tight')
        plt.show()


if __name__ == '__main__':
    main()
