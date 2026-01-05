
# 2D Arcade Game Engine (Pac-Man) 🕹️

A custom-built modular game engine inspired by Pac-Man, engineered to demonstrate efficient Data Structures and Algorithms in real-time simulations.

## 🚀 Key Engineering Features

### 1. BFS Pathfinding AI (Graph Theory) 🧠
The Red Ghost uses **Breadth-First Search (BFS)** to calculate the shortest path to the player in real-time. 
- **Algorithm:** Uses a `Queue` (deque) to explore the grid layer-by-layer.
- **Result:** Guarantees optimal tracking without "cheating" (knowing player coordinates magically).

### 2. Optimized Spatial Collision Detection ⚡
- Replaced standard O(N) iteration checks with a **Mutable Matrix** (List of Lists).
- **Benefit:** Allows for **O(1) Spatial Lookup** to instantly determine if a move is valid, significantly reducing CPU cycles per frame.

### 3. Smart Inertia & Vector Persistence 🔄
- Implemented a custom movement algorithm for secondary ghosts to prevent "jittering" (oscillating back and forth).
- Ghosts calculate vectors and filter out "U-Turns" unless in a dead-end, creating smooth, organic patrol behaviors.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Library:** Pygame (Rendering & Input Handling)
- **Concepts:** OOP, Graph Algorithms, Matrix Operations

## 🎮 How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/Roshan5105labs/Pacman-AI-Engine.git](https://github.com/Roshan5105labs/Pacman-AI-Engine.git)
   ```
2. Install Dependencies:
 ```bash
   pip install pygame
```
3. Run the engine:
 ```bash
  python main.py
```

## 🔮 Future Improvements
- **A* (A-Star) Pathfinding:** Upgrade the BFS algorithm to A* to account for movement costs (e.g., mud tiles).
- **Multi-Threading:** Move the AI pathfinding calculations to a separate thread to prevent frame drops on larger maps.
- **Config File:** Load map layouts from an external `.json` file instead of hardcoding the matrix.
