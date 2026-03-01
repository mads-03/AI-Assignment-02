"""
Grid and Node classes for the pathfinding environment
"""

import random
from config import *


class Node:
    """
    Represents a single cell in the grid
    """
    
    def __init__(self, row, col):
        """
        Initialize a node
        
        Args:
            row: Row index in grid
            col: Column index in grid
        """
        self.row = row
        self.col = col
        self.is_wall = False
        
        # Pathfinding attributes
        self.g = float('inf')  # Cost from start
        self.h = 0             # Heuristic cost to goal
        self.f = float('inf')  # Total cost (g + h)
        self.parent = None     # Parent node in path
        
        # Visualization states
        self.is_start = False
        self.is_goal = False
        self.is_visited = False
        self.is_frontier = False
        self.is_path = False
        
        # Neighbors cache
        self.neighbors = []
    
    def reset_search_state(self):
        """Reset node state for new search (keep walls)"""
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None
        self.is_visited = False
        self.is_frontier = False
        self.is_path = False
    
    def __lt__(self, other):
        """Comparison for priority queue (by f value)"""
        return self.f < other.f
    
    def __eq__(self, other):
        """Equality check by position"""
        if other is None:
            return False
        return self.row == other.row and self.col == other.col
    
    def __hash__(self):
        """Hash for set operations"""
        return hash((self.row, self.col))
    
    def __repr__(self):
        """String representation"""
        return f"Node({self.row}, {self.col})"


class Grid:
    """
    Represents the entire navigation grid
    """
    
    def __init__(self, rows, cols):
        """
        Initialize grid
        
        Args:
            rows: Number of rows
            cols: Number of columns
        """
        self.rows = rows
        self.cols = cols
        self.grid = []
        self.start = None
        self.goal = None
        
        # Create grid
        self._create_grid()
    
    def _create_grid(self):
        """Create 2D grid of nodes"""
        self.grid = []
        for row in range(self.rows):
            self.grid.append([])
            for col in range(self.cols):
                node = Node(row, col)
                self.grid[row].append(node)
        
        # Update all neighbors
        self._update_all_neighbors()
    
    def _update_all_neighbors(self):
        """Update neighbor lists for all nodes"""
        for row in range(self.rows):
            for col in range(self.cols):
                self._update_neighbors(self.grid[row][col])
    
    def _update_neighbors(self, node):
        """
        Update neighbor list for a single node
        Uses 4-directional movement (up, down, left, right)
        
        Args:
            node: Node to update neighbors for
        """
        node.neighbors = []
        
        # Down
        if node.row < self.rows - 1:
            neighbor = self.grid[node.row + 1][node.col]
            if not neighbor.is_wall:
                node.neighbors.append(neighbor)
        
        # Up
        if node.row > 0:
            neighbor = self.grid[node.row - 1][node.col]
            if not neighbor.is_wall:
                node.neighbors.append(neighbor)
        
        # Right
        if node.col < self.cols - 1:
            neighbor = self.grid[node.row][node.col + 1]
            if not neighbor.is_wall:
                node.neighbors.append(neighbor)
        
        # Left
        if node.col > 0:
            neighbor = self.grid[node.row][node.col - 1]
            if not neighbor.is_wall:
                node.neighbors.append(neighbor)
    
    def get_node(self, row, col):
        """
        Get node at position
        
        Args:
            row: Row index
            col: Column index
        
        Returns:
            Node or None if out of bounds
        """
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None
    
    def set_start(self, row, col):
        """Set start node"""
        if self.start:
            self.start.is_start = False
        
        self.start = self.get_node(row, col)
        if self.start:
            self.start.is_start = True
            self.start.is_wall = False
    
    def set_goal(self, row, col):
        """Set goal node"""
        if self.goal:
            self.goal.is_goal = False
        
        self.goal = self.get_node(row, col)
        if self.goal:
            self.goal.is_goal = True
            self.goal.is_wall = False
    
    def set_wall(self, row, col, is_wall=True):
        """
        Set or remove wall
        
        Args:
            row: Row index
            col: Column index
            is_wall: True to add wall, False to remove
        """
        node = self.get_node(row, col)
        if node and not node.is_start and not node.is_goal:
            node.is_wall = is_wall
            # Update neighbors of surrounding nodes
            self._update_neighbors_around(row, col)
    
    def _update_neighbors_around(self, row, col):
        """Update neighbors for node and its adjacent nodes"""
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                node = self.get_node(row + dr, col + dc)
                if node:
                    self._update_neighbors(node)
    
    def reset_search_state(self):
        """Reset all nodes for new search"""
        for row in range(self.rows):
            for col in range(self.cols):
                self.grid[row][col].reset_search_state()
    
    def clear_walls(self):
        """Remove all walls from grid"""
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col].is_wall:
                    self.grid[row][col].is_wall = False
        self._update_all_neighbors()
    
    def generate_random_obstacles(self, density=0.25):
        """
        Generate random obstacles
        
        Args:
            density: Proportion of grid to fill with obstacles (0.0 - 1.0)
        """
        self.clear_walls()
        
        total_cells = self.rows * self.cols
        num_obstacles = int(total_cells * density)
        
        placed = 0
        attempts = 0
        max_attempts = num_obstacles * 10
        
        while placed < num_obstacles and attempts < max_attempts:
            row = random.randint(0, self.rows - 1)
            col = random.randint(0, self.cols - 1)
            
            node = self.get_node(row, col)
            
            # Don't place on start, goal, or existing walls
            if node and not node.is_wall and not node.is_start and not node.is_goal:
                node.is_wall = True
                placed += 1
            
            attempts += 1
        
        self._update_all_neighbors()
    
    def add_random_obstacle(self, exclude_positions=None):
        """
        Add a single random obstacle (for dynamic mode)
        
        Args:
            exclude_positions: List of (row, col) tuples to exclude
        
        Returns:
            Tuple (row, col) of placed obstacle, or None if failed
        """
        if exclude_positions is None:
            exclude_positions = []
        
        # Get all free positions
        free_positions = []
        for row in range(self.rows):
            for col in range(self.cols):
                node = self.grid[row][col]
                if (not node.is_wall and 
                    not node.is_start and 
                    not node.is_goal and
                    (row, col) not in exclude_positions):
                    free_positions.append((row, col))
        
        if not free_positions:
            return None
        
        # Pick random position
        row, col = random.choice(free_positions)
        self.set_wall(row, col, True)
        
        return (row, col)