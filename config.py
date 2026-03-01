"""
Global configuration constants for the Dynamic Pathfinding Agent project.

Important:
- This file is intentionally imported with `from config import *` in some modules.
- Therefore, constants must exist at import-time (no runtime initialization).
"""

# Grid dimensions (user-adjustable by editing these values)
GRID_ROWS = 20
GRID_COLS = 40

# Cell size in pixels
CELL_SIZE = 25

# Window dimensions (calculated)
WINDOW_WIDTH = GRID_COLS * CELL_SIZE
WINDOW_HEIGHT = GRID_ROWS * CELL_SIZE + 150  # extra space for dashboard

# FPS
FPS = 60

# Colors (RGB)
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_GRAY = (128, 128, 128)
COLOR_LIGHT_GRAY = (200, 200, 200)

COLOR_ORANGE = (255, 165, 0)   # Start
COLOR_PURPLE = (128, 0, 128)   # Goal
COLOR_YELLOW = (255, 255, 0)   # Frontier
COLOR_BLUE = (0, 0, 255)       # Visited (default)
COLOR_RED = (255, 0, 0)        # Alternative visited color
COLOR_GREEN = (0, 255, 0)      # Final path
COLOR_AGENT = (255, 255, 255)  # Agent

# Algorithm types
ALGORITHM_ASTAR = "A*"
ALGORITHM_GBFS = "GBFS"

# Heuristic types
HEURISTIC_MANHATTAN = "Manhattan"
HEURISTIC_EUCLIDEAN = "Euclidean"

# Dynamic mode settings
DYNAMIC_OBSTACLE_PROBABILITY = 0.02  # 2% chance per movement step

# Animation / movement timing (ms)
ANIMATION_DELAY = 50     # search visualization (reserved if you extend step-by-step)
AGENT_MOVE_DELAY = 100   # agent movement speed

# Default settings
DEFAULT_ALGORITHM = ALGORITHM_ASTAR
DEFAULT_HEURISTIC = HEURISTIC_MANHATTAN
DEFAULT_DYNAMIC_MODE = False
DEFAULT_OBSTACLE_DENSITY = 0.25

# Default Start/Goal positions
DEFAULT_START = (GRID_ROWS // 2, 5)
DEFAULT_GOAL = (GRID_ROWS // 2, GRID_COLS - 6)