# Dynamic Pathfinding Agent with Real-Time Re-Planning

A sophisticated grid-based navigation system implementing informed search algorithms with dynamic obstacle handling and real-time path re-planning capabilities.

## 🎯 Project Overview

This project implements an intelligent pathfinding agent that navigates through a grid-based environment from a start node to a goal node while avoiding obstacles. The system features dynamic obstacle spawning during runtime and autonomous re-planning capabilities when the agent's path becomes obstructed.

## ✨ Features

### Core Pathfinding Algorithms
- **A\* Search**: Optimal pathfinding using f(n) = g(n) + h(n)
- **Greedy Best-First Search (GBFS)**: Faster but potentially suboptimal using f(n) = h(n)

### Heuristic Functions
- **Manhattan Distance**: |x₁ - x₂| + |y₁ - y₂| (optimal for 4-directional movement)
- **Euclidean Distance**: √[(x₁ - x₂)² + (y₁ - y₂)²] (straight-line distance)

### Dynamic Environment
- **Real-Time Obstacle Spawning**: Random obstacles appear during agent movement
- **Intelligent Re-Planning**: Agent automatically detects path obstruction and recalculates route
- **Path Integrity Checking**: Only re-plans when current path is actually blocked

### Visualization
- **Step-by-Step Search Animation**: Watch the algorithm explore the grid
- **Color-Coded States**:
  - 🟠 Orange: Start node
  - 🟣 Purple: Goal node
  - ⬛ Black: Obstacles/Walls
  - 🟡 Yellow: Frontier nodes
  - 🔵 Blue: Visited nodes
  - 🟢 Green: Final path
  - ⬜ White: Agent position

### Interactive Controls
- **Map Editor**: Draw and erase walls with mouse
- **Algorithm Selection**: Switch between A* and GBFS
- **Heuristic Selection**: Toggle between Manhattan and Euclidean
- **Dynamic Mode**: Enable/disable real-time obstacle spawning
- **Random Map Generation**: Generate maps with configurable obstacle density

### Performance Metrics
Real-time display of:
- Nodes visited
- Path cost (number of steps)
- Execution time (milliseconds)
- Number of re-plans performed

## 📋 Requirements

- Python 3.7+
- Pygame 2.5.0+

## 🚀 Installation

1. **Clone or download the project**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

Alternatively, install Pygame directly:
```bash
pip install pygame
```

3. **Verify installation**:
```bash
python -c "import pygame; print(pygame.ver)"
```

## 🎮 Usage

### Running the Application

```bash
python main.py
```

### Controls

#### Algorithm Selection
- **A**: Select A* algorithm (optimal)
- **G**: Select Greedy Best-First Search (faster)

#### Heuristic Selection
- **M**: Manhattan distance heuristic
- **E**: Euclidean distance heuristic

#### Simulation Controls
- **SPACE**: Start pathfinding
- **R**: Reset simulation
- **C**: Clear all walls
- **D**: Toggle Dynamic Mode (enable/disable obstacle spawning)

#### Map Editor
- **Left Mouse Button**: Draw walls (click and drag supported)
- **Right Mouse Button**: Erase walls (click and drag supported)

### Workflow

1. **Configure Settings** (optional):
   - Press `A` or `G` to select algorithm
   - Press `M` or `E` to select heuristic
   - Press `D` to enable Dynamic Mode

2. **Design Map** (optional):
   - Use mouse to draw/erase walls
   - Or press `C` to start with pre-generated random map

3. **Start Simulation**:
   - Press `SPACE` to begin pathfinding

4. **Observe**:
   - Watch the search algorithm explore the grid
   - See the agent follow the planned path
   - In Dynamic Mode, observe re-planning when obstacles appear

5. **Reset and Repeat**:
   - Press `R` to reset and try different configurations

## 📁 Project Structure

```
dynamic-pathfinding-agent/
│
├── main.py           # Main application and GUI loop
├── grid.py           # Grid and Node classes
├── algorithms.py     # A* and GBFS implementations
├── agent.py          # Agent class with re-planning logic
├── heuristics.py     # Heuristic functions
├── config.py         # Configuration constants
├── utils.py          # Utility functions for drawing
├── README.md         # This file
└── requirements.txt  # Python dependencies
```

## 🏗️ Architecture

### Node Class (`grid.py`)
Represents a single grid cell with:
- Position (row, col)
- Pathfinding costs (g, h, f)
- Parent pointer for path reconstruction
- State flags (visited, frontier, path, wall)
- Neighbor relationships

### Grid Class (`grid.py`)
Manages the entire navigation environment:
- 2D array of Node objects
- Start and goal node references
- Wall placement and removal
- Random obstacle generation
- Neighbor relationship updates

### Agent Class (`agent.py`)
Autonomous navigation entity:
- Maintains current position
- Stores planned path
- Detects path obstruction
- Triggers re-planning when needed
- Tracks cumulative metrics

### Algorithm Implementations (`algorithms.py`)
Both algorithms return `PathfindingResult` containing:
- Complete path from start to goal
- Number of nodes visited
- Path cost
- Execution time
- Success status

## 🧪 Algorithm Comparison

### A* Search
**Formula**: f(n) = g(n) + h(n)
- **Optimality**: Guaranteed optimal path with admissible heuristic
- **Completeness**: Yes, will find path if exists
- **Space Complexity**: O(b^d) where b=branching factor, d=depth
- **Time Complexity**: O(b^d)
- **Best For**: When path optimality is critical

### Greedy Best-First Search
**Formula**: f(n) = h(n)
- **Optimality**: Not guaranteed
- **Completeness**: No, can get stuck in loops
- **Space Complexity**: O(b^m) where m=maximum depth
- **Time Complexity**: O(b^m)
- **Best For**: When speed is more important than optimality

## 🎓 Academic Context

This project demonstrates:
- **Informed Search Algorithms**: Using heuristics to guide search
- **Graph Search vs Tree Search**: Closed set prevents revisiting
- **Admissible Heuristics**: Manhattan and Euclidean never overestimate
- **Dynamic Environments**: Handling changes during execution
- **Real-Time Decision Making**: Agent responds to environmental changes
- **Algorithm Visualization**: Understanding internal behavior

## ⚙️ Configuration

Edit `config.py` to customize:
- Grid dimensions (`GRID_ROWS`, `GRID_COLS`)
- Cell size (`CELL_SIZE`)
- Animation speed (`ANIMATION_DELAY`, `AGENT_MOVE_DELAY`)
- Dynamic obstacle probability (`DYNAMIC_OBSTACLE_PROBABILITY`)
- Colors and visual settings
- Default start/goal positions

## 🐛 Troubleshooting

### Pygame not installing
```bash
# Try upgrading pip first
python -m pip install --upgrade pip
pip install pygame
```

### "No module named pygame"
Ensure you're using the correct Python interpreter:
```bash
python3 main.py
```

### Window not appearing
Check that your system supports Pygame display:
```bash
python -c "import pygame; pygame.init(); print('OK')"
```

### Performance issues
- Reduce grid size in `config.py`
- Increase `ANIMATION_DELAY` for slower visualization
- Disable dynamic mode for simpler scenarios

## 📊 Performance Metrics Explained

- **Nodes Visited**: Total nodes explored across all searches (including re-plans)
- **Path Cost**: Length of current planned path (number of steps)
- **Execution Time**: Cumulative time spent computing paths (milliseconds)
- **Re-plans**: Number of times agent had to recalculate path due to obstruction

## 🖼️ Screenshots

*[Screenshots would be placed here showing:]*
- Initial grid with obstacles
- Search algorithm in progress
- Agent following path
- Dynamic obstacle spawning
- Re-planning in action
- Metrics dashboard

## 📝 License

This project is for academic purposes.

## 👥 Authors

Academic AI Assignment - Dynamic Pathfinding Agent

## 🙏 Acknowledgments

- Grid-based pathfinding concepts from AI textbooks
- Pygame library for visualization
- Python heapq module for efficient priority queue implementation

---

**Note**: This is an educational project demonstrating fundamental AI concepts in pathfinding and dynamic planning. It is designed to be easily understood, modified, and extended for learning purposes.