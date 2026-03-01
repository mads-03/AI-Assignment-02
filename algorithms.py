"""
Pathfinding algorithms: A* and Greedy Best-First Search
"""

import heapq
import time
from heuristics import get_heuristic_function


class PathfindingResult:
    """
    Container for pathfinding results and metrics
    """
    
    def __init__(self):
        self.path = []
        self.nodes_visited = 0
        self.path_cost = 0
        self.execution_time = 0  # milliseconds
        self.success = False
        self.search_steps = []  # For visualization


def reconstruct_path(goal_node):
    """
    Reconstruct path from goal to start using parent pointers
    
    Args:
        goal_node: The goal node with parent chain
    
    Returns:
        List of nodes from start to goal
    """
    path = []
    current = goal_node
    
    while current:
        path.append(current)
        current = current.parent
    
    path.reverse()
    return path


def a_star_search(grid, start, goal, heuristic_name, step_callback=None):
    """
    A* Search Algorithm
    f(n) = g(n) + h(n)
    
    Guarantees optimal path with admissible heuristic
    
    Args:
        grid: Grid object
        start: Start node
        goal: Goal node
        heuristic_name: Name of heuristic function to use
        step_callback: Optional callback function called each step for visualization
    
    Returns:
        PathfindingResult object
    """
    result = PathfindingResult()
    start_time = time.time()
    
    # Get heuristic function
    heuristic = get_heuristic_function(heuristic_name)
    
    # Initialize
    grid.reset_search_state()
    
    # Priority queue: (f_score, counter, node)
    # Counter prevents comparison of nodes when f_scores are equal
    counter = 0
    open_set = []
    
    # Initialize start node
    start.g = 0
    start.h = heuristic(start, goal)
    start.f = start.g + start.h
    
    heapq.heappush(open_set, (start.f, counter, start))
    counter += 1
    
    # Track nodes in open set for O(1) membership check
    open_set_hash = {start}
    
    # Closed set (visited)
    closed_set = set()
    
    nodes_visited = 0
    
    # Main loop
    while open_set:
        # Get node with lowest f score
        current_f, _, current = heapq.heappop(open_set)
        open_set_hash.discard(current)
        
        # Mark as visited
        if current not in closed_set:
            current.is_visited = True
            closed_set.add(current)
            nodes_visited += 1
            
            # Visualization callback
            if step_callback:
                step_callback(current, open_set_hash, closed_set)
        
        # Check if goal reached
        if current == goal:
            result.path = reconstruct_path(goal)
            result.path_cost = goal.g
            result.nodes_visited = nodes_visited
            result.success = True
            break
        
        # Explore neighbors
        for neighbor in current.neighbors:
            if neighbor in closed_set:
                continue
            
            # Calculate tentative g score
            tentative_g = current.g + 1  # Cost is 1 for grid movement
            
            # If this path to neighbor is better
            if tentative_g < neighbor.g:
                # Update neighbor
                neighbor.parent = current
                neighbor.g = tentative_g
                neighbor.h = heuristic(neighbor, goal)
                neighbor.f = neighbor.g + neighbor.h
                
                # Add to open set if not already there
                if neighbor not in open_set_hash:
                    heapq.heappush(open_set, (neighbor.f, counter, neighbor))
                    counter += 1
                    open_set_hash.add(neighbor)
                    neighbor.is_frontier = True
    
    # Calculate execution time
    end_time = time.time()
    result.execution_time = (end_time - start_time) * 1000  # Convert to ms
    
    return result


def greedy_best_first_search(grid, start, goal, heuristic_name, step_callback=None):
    """
    Greedy Best-First Search Algorithm
    f(n) = h(n) only
    
    Does NOT guarantee optimal path - selects node closest to goal
    Faster but may find suboptimal paths
    
    Args:
        grid: Grid object
        start: Start node
        goal: Goal node
        heuristic_name: Name of heuristic function to use
        step_callback: Optional callback function called each step
    
    Returns:
        PathfindingResult object
    """
    result = PathfindingResult()
    start_time = time.time()
    
    # Get heuristic function
    heuristic = get_heuristic_function(heuristic_name)
    
    # Initialize
    grid.reset_search_state()
    
    # Priority queue: (h_score, counter, node)
    counter = 0
    open_set = []
    
    # Initialize start node
    start.g = 0
    start.h = heuristic(start, goal)
    start.f = start.h  # GBFS only uses h(n)
    
    heapq.heappush(open_set, (start.h, counter, start))
    counter += 1
    
    # Track nodes in open set
    open_set_hash = {start}
    
    # Closed set
    closed_set = set()
    
    nodes_visited = 0
    
    # Main loop
    while open_set:
        # Get node with lowest h score (closest to goal)
        current_h, _, current = heapq.heappop(open_set)
        open_set_hash.discard(current)
        
        # Mark as visited
        if current not in closed_set:
            current.is_visited = True
            closed_set.add(current)
            nodes_visited += 1
            
            # Visualization callback
            if step_callback:
                step_callback(current, open_set_hash, closed_set)
        
        # Check if goal reached
        if current == goal:
            result.path = reconstruct_path(goal)
            # Calculate actual path cost
            path_cost = 0
            for i in range(len(result.path) - 1):
                path_cost += 1
            result.path_cost = path_cost
            result.nodes_visited = nodes_visited
            result.success = True
            break
        
        # Explore neighbors
        for neighbor in current.neighbors:
            if neighbor in closed_set:
                continue
            
            # Update g score for path reconstruction
            tentative_g = current.g + 1
            
            if tentative_g < neighbor.g:
                neighbor.parent = current
                neighbor.g = tentative_g
                neighbor.h = heuristic(neighbor, goal)
                neighbor.f = neighbor.h  # Only h matters for GBFS
                
                if neighbor not in open_set_hash:
                    heapq.heappush(open_set, (neighbor.h, counter, neighbor))
                    counter += 1
                    open_set_hash.add(neighbor)
                    neighbor.is_frontier = True
    
    # Calculate execution time
    end_time = time.time()
    result.execution_time = (end_time - start_time) * 1000  # Convert to ms
    
    return result


def get_algorithm(algorithm_name):
    """
    Factory function to get algorithm by name
    
    Args:
        algorithm_name: String identifier for algorithm
    
    Returns:
        Algorithm function
    """
    algorithms = {
        "A*": a_star_search,
        "GBFS": greedy_best_first_search
    }
    
    return algorithms.get(algorithm_name, a_star_search)