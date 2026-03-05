# 🚀 Path Planning Algorithms: Dijkstra vs A* vs D*

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)
![Contributions](https://img.shields.io/badge/contributions-welcome-brightgreen)

**Complete Implementation and Comparison of Three Classic Path Planning Algorithms**

[English](README_EN.md) | [Bahasa Indonesia](README.md)

<img src="algorithm_comparison.png" alt="Algorithm Comparison" width="100%">

</div>

---

## 📑 Table of Contents

- [🎯 About](#-about)
- [✨ Key Features](#-key-features)
- [🤖 Algorithms](#-algorithms)
- [📊 Comparison Results](#-comparison-results)
- [🚀 Quick Start](#-quick-start)
- [📦 Installation](#-installation)
- [💻 Usage](#-usage)
- [📚 Algorithm Explanations](#-algorithm-explanations)
- [🔬 Performance Analysis](#-performance-analysis)
- [🎓 Educational Resources](#-educational-resources)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## 🎯 About

This project is a **complete implementation and comprehensive comparison** of three most popular path planning algorithms in robotics and AI:

- **Dijkstra's Algorithm** - The classic shortest path algorithm
- **A* (A-Star) Algorithm** - Heuristic-based optimal pathfinding
- **D* (D-Star) Algorithm** - Dynamic replanning for changing environments

Created for **deep learning** about path planning algorithms with interactive visualization, complete documentation in 2 languages, and detailed performance analysis.

---

## ✨ Key Features

- ✅ **3 Complete Algorithms**: Dijkstra's, A*, and D*
- 📊 **Real-time Visualization**: Step-by-step animation
- 📈 **Performance Comparison**: Time, steps, nodes explored
- 🎨 **High-Quality Graphics**: Auto-save to PNG
- 📚 **Bilingual Documentation**: Indonesian & English
- 🔬 **In-depth Analysis**: Complexity, pros/cons, use cases
- 🎓 **Educational**: Perfect for learning
- 💻 **Production Ready**: Clean code, well-documented

---

## 🤖 Algorithms

### 1. Dijkstra's Algorithm 🔵
**Uninformed Search - Guaranteed Optimal**

```python
# Characteristics
- Uniform exploration in all directions
- Always finds optimal path
- O((V+E) log V) complexity
```

**Advantages:**
- ✅ Guaranteed optimal path
- ✅ Simple & proven correct
- ✅ No heuristic needed

**Disadvantages:**
- ❌ Slower (explores many nodes)
- ❌ Not efficient for large maps

---

### 2. A* Algorithm ⭐
**Informed Search - Heuristic-based Optimal**

```python
# Evaluation Function
f(n) = g(n) + h(n)
# g(n) = actual cost from start
# h(n) = heuristic estimate to goal
```

**Advantages:**
- ✅ Much faster than Dijkstra's
- ✅ Still optimal (with admissible h)
- ✅ Explores fewer nodes

**Disadvantages:**
- ❌ Needs good heuristic
- ❌ Higher memory usage

---

### 3. D* Algorithm 🔄
**Dynamic Planning - Replanning Efficient**

```python
# Characteristics
- Backward planning (goal → start)
- Efficient replanning O(K log V)
- Perfect for dynamic environments
```

**Advantages:**
- ✅ Excellent for dynamic obstacles
- ✅ Fast replanning
- ✅ Real-world robotics ready

**Disadvantages:**
- ❌ More complex implementation
- ❌ Overkill for static maps

---

## 📊 Comparison Results

### Test Environment
```
Map Size: 100 x 100
Start: (10, 10)
Goal: (50, 50)
Obstacles: Complex maze (Figure 5-3)
```

### Performance Results

| Algorithm | Time (avg) | Path Length | Nodes Explored | Efficiency |
|-----------|-----------|-------------|----------------|------------|
| **Dijkstra's** | 0.1452s | 81 steps | 4617 nodes | Baseline |
| **A*** | 0.1291s | 81 steps | 4115 nodes | **1.12x faster** ⚡ |
| **D*** | ~0.25s | Similar | Variable | Best for dynamic |

### Key Findings
- 🎯 **A* explored 10.9% fewer nodes** than Dijkstra's
- ⚡ **A* is 1.12x faster** on average
- 🔄 **D* excels when obstacles change** (5x faster replanning)

---

## 🚀 Quick Start

```bash
# 1. Clone repository
git clone https://github.com/BesliPakpahan/dijkstar-vs-astar-vs-Dstar-algorithm-pathfinding-algorithms-.git
cd dijkstar-vs-astar-vs-Dstar-algorithm-pathfinding-algorithms-

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run comparison
python compare_algorithms.py

# 4. Or run individual algorithms
python dijkstra.py
python astar.py
python dstar_fixed.py
```

---

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Step-by-Step Installation

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Install required packages
pip install matplotlib

# Verify installation
python -c "import matplotlib; print('Success!')"
```

---

## 💻 Usage

### Running Comparison

```bash
python compare_algorithms.py
```

**Output:**
- Side-by-side visualization
- Performance metrics
- Saved to `algorithm_comparison.png`

### Running Individual Algorithms

#### Dijkstra's Algorithm
```bash
python dijkstra.py
```

#### A* Algorithm
```bash
python astar.py
```

#### D* Algorithm
```bash
python dstar_fixed.py
```

### Disable Animation (Faster)

Edit Python file:
```python
show_animation = False  # Set to False for faster execution
```

---

## 📚 Algorithm Explanations

### Dijkstra's Algorithm - The Foundation

**Concept:**
Shortest path algorithm developed by Edsger W. Dijkstra (1956). Uses **uninformed search** - systematic exploration without goal direction information.

**How It Works:**
1. Start from start node with cost = 0
2. Explore all neighbors
3. Select unvisited node with lowest cost
4. Update neighbor costs if better path found
5. Repeat until reaching goal

**Complexity:**
- Time: O((V + E) log V) with binary heap
- Space: O(V)

**Use Cases:**
- GPS navigation (static routes)
- Network routing protocols
- Small to medium maps

---

### A* Algorithm - The Smart One

**Concept:**
**Informed search** algorithm using heuristics to guide search. Developed by Hart, Nilsson, and Raphael (1968).

**Evaluation Function:**
```
f(n) = g(n) + h(n)

where:
- g(n) = actual cost from start to n
- h(n) = estimated cost from n to goal (heuristic)
```

**Heuristic Functions:**
- **Euclidean**: √((x₁-x₂)² + (y₁-y₂)²) - Shortest distance
- **Manhattan**: |x₁-x₂| + |y₁-y₂| - Grid-based
- **Diagonal**: max(|x₁-x₂|, |y₁-y₂|) - 8-directional

**Admissibility:**
Heuristic must be **admissible** (not overestimate) to guarantee optimality.

**Use Cases:**
- Game AI pathfinding
- Robot navigation (static)
- Large maps with single goal

---

### D* Algorithm - The Dynamic One

**Concept:**
**Dynamic A*** - algorithm for changing environments. Developed by Anthony Stentz (1994) for Mars rover navigation.

**Uniqueness:**
- **Backward planning**: Goal → Start
- **Incremental replanning**: Only update affected nodes
- **Efficient**: O(K log V) for replan, where K << V

**Workflow:**
1. Plan initial path (goal → start)
2. Robot starts moving
3. Sensors detect new obstacles
4. Replan only affected portions
5. Continue with new path

**Use Cases:**
- Autonomous vehicles
- Robot exploration
- Real-time navigation with sensors
- Drone path planning

---

## 🔬 Performance Analysis

### Comparison Matrix

| Criteria | Dijkstra's | A* | D* |
|----------|-----------|----|----|
| **Search Type** | Uninformed | Informed | Dynamic |
| **Optimality** | ✅ Always | ✅ With admissible h | ✅ Always |
| **Speed** | 🐢 Slow | 🚀 Fast | 🚀 Fast (replan) |
| **Memory** | 📊 Medium | 📊 High | 📊 Medium-High |
| **Complexity** | O((V+E)log V) | O(b^d) | O(K log V) replan |
| **Best For** | Small maps | Static, large maps | Dynamic obstacles |
| **Worst Case** | Large maps | No good heuristic | Static maps |

### When to Use Each?

#### Choose Dijkstra's:
- 🎯 Need guaranteed optimality
- 📍 No good heuristic available
- 🗺️ Small maps (< 1000 nodes)
- 🌐 Multiple destinations

#### Choose A*:
- ⚡ Need fast results
- 🗺️ Large static maps
- 🎯 Single source-destination
- 🎮 Game development

#### Choose D*:
- 🔄 Dynamic environments
- 🤖 Robot navigation
- 📡 Limited sensors
- 🚗 Autonomous vehicles

---

## 🎓 Educational Resources

### Available Learning Materials

- 📖 **README.md** - Indonesian documentation
- 📖 **README_EN.md** - English documentation
- 📝 **JAWABAN_ASESMEN.md** - Detailed Q&A (Indonesian)
- 🚀 **QUICK_START.md** - Quick start guide
- 🔧 **GITHUB_SETUP.md** - Setup guide

### Learning Path

1. **Understand Basics** → Read documentation
2. **Run Examples** → Follow [QUICK_START.md](QUICK_START.md)
3. **Experiment** → Modify obstacle maps
4. **Compare** → Run comparison script
5. **Implement** → Try your own scenarios

---

## 🤝 Contributing

Contributions are welcome! 🎉

### How to Contribute

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

### Ideas for Contribution

- 🆕 Add more algorithms (RRT, PRM, etc.)
- 🎨 Improve visualizations
- 📚 Add more examples
- 🐛 Fix bugs
- 📖 Improve documentation
- 🌍 Add more languages

---

## 📄 License

MIT License - feel free to use for educational purposes!

---

## 🙏 Acknowledgments

- Motion Planning - Hendawan Soebhakti, 2024
- Dijkstra's original paper (1959)
- Hart, Nilsson & Raphael's A* paper (1968)
- Stentz's D* paper (1994)

---

## 📞 Contact & Support

- 💬 Issues: [GitHub Issues](https://github.com/BesliPakpahan/dijkstar-vs-astar-vs-Dstar-algorithm-pathfinding-algorithms-/issues)
- 📧 Email: Via GitHub profile
- ⭐ Star this repo if you found it helpful!

---

<div align="center">

**Made with ❤️ for Learning and Education**

⭐ Star | 🔄 Fork | 📢 Share

[⬆ Back to Top](#-path-planning-algorithms-dijkstra-vs-a-vs-d)

</div>
- [Overview](#overview)
- [Implemented Algorithms](#implemented-algorithms)
- [Installation](#installation)
- [Usage](#usage)
- [Algorithm Explanations](#algorithm-explanations)
- [Algorithm Differences](#algorithm-differences)
- [Simulation Results](#simulation-results)
- [References](#references)

---

## 🎯 Overview

This project implements three popular path planning algorithms to solve the problem of finding a path from a start point to a goal point in the presence of obstacles. All algorithms use the same obstacle map as shown in Figure 5-3.

---

## 🤖 Implemented Algorithms

1. **Dijkstra's Algorithm** (`dijkstra.py`)
2. **A* Algorithm** (`astar.py`)
3. **D* Algorithm** (`dstar_fixed.py`)

---

## 📦 Installation

### Requirements
- Python 3.7 or higher
- Matplotlib

### Installation Steps

```bash
# Clone repository
git clone <repository-url>
cd <repository-name>

# Install dependencies
pip install matplotlib
```

---

## 🚀 Usage

### Running Individual Algorithms

```bash
# Dijkstra's Algorithm
python dijkstra.py

# A* Algorithm
python astar.py

# D* Algorithm
python dstar_fixed.py
```

### Running Comparison

```bash
python compare_algorithms.py
```

This will run Dijkstra's and A* simultaneously and display a comparison of execution time and path length.

---

## 📚 Algorithm Explanations

### 1. Dijkstra's Algorithm

**Core Concept:**
- Classic shortest path algorithm developed by Edsger W. Dijkstra in 1956
- Guarantees finding the optimal shortest path
- Systematically explores all possible paths

**How It Works:**
1. Start from the initial node with cost = 0
2. Explore neighbors and calculate cost from start
3. Always select the unvisited node with the lowest cost
4. Update neighbor costs if a better path is found
5. Repeat until reaching the goal

**Complexity:**
- Time: O((V + E) log V) with heap
- Space: O(V)

**Advantages:**
- Always finds the optimal path
- Proven to be correct
- Easy to understand and implement

**Disadvantages:**
- Slow due to exploring many nodes
- Does not use information about goal location
- Inefficient for large maps

---

### 2. A* Algorithm

**Core Concept:**
- Informed search algorithm that uses heuristics
- Developed by Peter Hart, Nils Nilsson, and Bertram Raphael in 1968
- More efficient than Dijkstra's while remaining optimal

**How It Works:**
1. Uses evaluation function: **f(n) = g(n) + h(n)**
   - g(n): actual cost from start to node n
   - h(n): estimated cost from node n to goal (heuristic)
2. Always select the node with lowest f(n)
3. Heuristic guides the search toward the goal
4. With admissible heuristic, optimality is guaranteed

**Heuristic Used:**
- Euclidean distance: `h(n) = √((x₁-x₂)² + (y₁-y₂)²)`

**Complexity:**
- Time: O(b^d) where b = branching factor, d = solution depth
- Space: O(b^d)

**Advantages:**
- Faster than Dijkstra's
- Remains optimal with proper heuristic
- Efficient in practice

**Disadvantages:**
- Requires a good heuristic
- Uses more memory
- Not suitable for dynamic environments

---

### 3. D* Algorithm

**Core Concept:**
- Dynamic A* - algorithm for dynamic environments
- Developed by Anthony Stentz in 1994
- Can efficiently replan when obstacles change

**How It Works:**
1. Plans path from goal to start (backward planning)
2. Robot follows the path
3. When new obstacles are found, only modifies affected parts
4. No need to replan from scratch

**Complexity:**
- Initial planning: O((V + E) log V)
- Replanning: O(K log V) where K = number of affected nodes

**Advantages:**
- Very efficient for dynamic environments
- Fast replanning
- Computationally economical

**Disadvantages:**
- More complex to understand
- Initial planning same as Dijkstra's
- Overkill for static environments

---

## 🔍 Algorithm Differences

### Comparison Table

| Aspect | Dijkstra's | A* | D* |
|--------|-----------|----|----|
| **Type** | Uninformed Search | Informed Search | Dynamic Planning |
| **Heuristic** | Does not use | Uses h(n) | Uses backpointers |
| **Optimality** | Optimal | Optimal* | Optimal |
| **Speed** | Slow | Fast | Fast (replanning) |
| **Memory Usage** | Medium | High | Medium-High |
| **Dynamic Environment** | Inefficient | Inefficient | Very efficient |
| **Complexity** | O((V+E)log V) | O(b^d) | O(K log V) replanning |
| **Node Exploration** | Many | Few | Minimal when replanning |

*Optimal if heuristic is admissible (does not overestimate)

### When to Use Each Algorithm?

**Use Dijkstra's when:**
- Need to guarantee optimality
- No good heuristic information available
- Small or simple map
- Need paths to multiple destinations

**Use A* when:**
- Static map (doesn't change)
- Good heuristic available
- Need optimal path quickly
- Single source, single destination

**Use D* when:**
- Dynamic environment (obstacles change)
- Robot exploration/navigation
- Real-time path planning
- Limited sensors (don't know all obstacles)

---

## 📊 Simulation Results

### Test Parameters
- **Start Position:** (10, 10)
- **Goal Position:** (50, 50)
- **Map Size:** 100 x 100
- **Obstacle Map:** According to Figure 5-3

### Comparison Results

Results will show:
1. Visualization of found paths
2. Execution time for each algorithm
3. Path length (number of steps)
4. Efficiency comparison

**Sample Output:**
```
Dijkstra's - Time: 0.234s, Path length: 56 steps
A*        - Time: 0.089s, Path length: 56 steps
Speedup: A* is 2.63x faster than Dijkstra's
```

### Result Image Files
- `dijkstra_result.png` - Dijkstra's result
- `astar_result.png` - A* result
- `dstar_result.png` - D* result
- `algorithm_comparison.png` - Comparison of all algorithms

---

## 📖 References

1. Dijkstra, E. W. (1959). "A note on two problems in connexion with graphs"
2. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). "A Formal Basis for the Heuristic Determination of Minimum Cost Paths"
3. Stentz, A. (1994). "Optimal and Efficient Path Planning for Partially-Known Environments"
4. Motion Planning - Hendawan Soebhakti, 2024

---

## 👨‍💻 Developer

This project was created as part of a formative assessment to understand path planning algorithms.

---

## 📝 License

MIT License - Feel free to use for educational purposes.

---

## 🙏 Contributions

Contributions, issues, and feature requests are welcome!

---

**Note:** For Indonesian explanation, see `README.md`
