"""
Agent class for pathfinding with dynamic re-planning
"""

import time
from algorithms import get_algorithm


class Agent:
    """
    Autonomous agent that navigates from start to goal
    Handles dynamic obstacle detection and re-planning
    """
    
    def __init__(self, grid, algorithm_name, heuristic_name):
        """
        Initialize agent
        
        Args:
            grid: Grid object
            algorithm_name: Name of pathfinding algorithm
            heuristic_name: Name of heuristic function
        """
        self.grid = grid
        self.algorithm_name = algorithm_name
        self.heuristic_name = heuristic_name
        
        self.current_position = None  # Current node
        self.planned_path = []        # Current planned path
        self.path_index = 0           # Current position in path
        
        self.total_nodes_visited = 0  # Cumulative across all searches
        self.total_execution_time = 0 # Cumulative execution time
        self.replan_count = 0         # Number of re-plans
        
        self.is_moving = False
        self.reached_goal = False
    
    def initialize(self, start_node):
        """
        Initialize agent at start position
        
        Args:
            start_node: Starting node
        """
        self.current_position = start_node
        self.planned_path = []
        self.path_index = 0
        self.total_nodes_visited = 0
        self.total_execution_time = 0
        self.replan_count = 0
        self.is_moving = False
        self.reached_goal = False
    
    def plan_path(self, step_callback=None):
        """
        Plan path from current position to goal
        
        Args:
            step_callback: Optional visualization callback
        
        Returns:
            PathfindingResult object
        """
        algorithm = get_algorithm(self.algorithm_name)
        
        result = algorithm(
            self.grid,
            self.current_position,
            self.grid.goal,
            self.heuristic_name,
            step_callback
        )
        
        if result.success:
            self.planned_path = result.path
            self.path_index = 0
            
            # Mark path on grid
            for node in self.planned_path:
                if not node.is_start and not node.is_goal:
                    node.is_path = True
            
            # Update cumulative metrics
            self.total_nodes_visited += result.nodes_visited
            self.total_execution_time += result.execution_time
        
        return result
    
    def detect_path_obstruction(self):
        """
        Check if current planned path is blocked by new obstacles
        
        Returns:
            True if path is obstructed, False otherwise
        """
        if not self.planned_path:
            return False
        
        # Check all nodes in remaining path
        for i in range(self.path_index, len(self.planned_path)):
            node = self.planned_path[i]
            if node.is_wall:
                return True
        
        return False
    
    def replan(self, step_callback=None):
        """
        Re-plan path from current position due to obstruction
        
        Args:
            step_callback: Optional visualization callback
        
        Returns:
            True if re-planning successful, False otherwise
        """
        self.replan_count += 1
        
        # Clear old path visualization (except visited nodes)
        for node in self.planned_path:
            if not node.is_start and not node.is_goal:
                node.is_path = False
        
        # Plan new path from current position
        result = self.plan_path(step_callback)
        
        return result.success
    
    def get_next_move(self):
        """
        Get next node in planned path
        
        Returns:
            Next node or None if at end of path
        """
        if not self.planned_path or self.path_index >= len(self.planned_path):
            return None
        
        # Skip current position if we're already there
        if self.path_index < len(self.planned_path):
            next_node = self.planned_path[self.path_index]
            if next_node == self.current_position and self.path_index < len(self.planned_path) - 1:
                self.path_index += 1
                next_node = self.planned_path[self.path_index]
            return next_node
        
        return None
    
    def move_to_next(self):
        """
        Move agent to next position in path
        
        Returns:
            True if moved successfully, False if reached goal or no path
        """
        next_node = self.get_next_move()
        
        if next_node is None:
            self.is_moving = False
            return False
        
        # Check if next node is blocked (shouldn't happen with proper re-planning)
        if next_node.is_wall:
            self.is_moving = False
            return False
        
        # Move to next node
        self.current_position = next_node
        self.path_index += 1
        
        # Check if reached goal
        if self.current_position == self.grid.goal:
            self.reached_goal = True
            self.is_moving = False
            return False
        
        return True
    
    def get_current_path_cost(self):
        """
        Calculate cost of current planned path
        
        Returns:
            Path cost (number of steps)
        """
        if not self.planned_path:
            return 0
        return len(self.planned_path) - 1  # Subtract 1 because start doesn't count
    
    def get_metrics(self):
        """
        Get current performance metrics
        
        Returns:
            Dictionary of metrics
        """
        return {
            'nodes_visited': self.total_nodes_visited,
            'path_cost': self.get_current_path_cost(),
            'execution_time': self.total_execution_time,
            'replan_count': self.replan_count,
            'reached_goal': self.reached_goal
        }