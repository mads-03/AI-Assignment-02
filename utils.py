"""
Utility functions for the pathfinding visualization
"""

import pygame
from config import *


def draw_text(surface, text, x, y, font_size=20, color=COLOR_BLACK):
    """
    Draw text on surface
    
    Args:
        surface: Pygame surface
        text: Text string to draw
        x: X coordinate
        y: Y coordinate
        font_size: Font size
        color: Text color
    """
    font = pygame.font.Font(None, font_size)
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, (x, y))


def get_grid_position(mouse_pos):
    """
    Convert mouse position to grid coordinates
    
    Args:
        mouse_pos: Tuple (x, y) of mouse position
    
    Returns:
        Tuple (row, col) or None if outside grid
    """
    x, y = mouse_pos
    
    # Check if within grid bounds
    if y >= GRID_ROWS * CELL_SIZE:
        return None
    
    row = y // CELL_SIZE
    col = x // CELL_SIZE
    
    if 0 <= row < GRID_ROWS and 0 <= col < GRID_COLS:
        return (row, col)
    
    return None


def draw_grid(surface, grid, agent=None):
    """
    Draw the entire grid with all nodes
    
    Args:
        surface: Pygame surface
        grid: Grid object
        agent: Optional Agent object to draw
    """
    # Draw cells
    for row in range(grid.rows):
        for col in range(grid.cols):
            node = grid.grid[row][col]
            x = col * CELL_SIZE
            y = row * CELL_SIZE
            
            # Determine color based on node state
            color = COLOR_WHITE
            
            if node.is_wall:
                color = COLOR_BLACK
            elif node.is_start:
                color = COLOR_ORANGE
            elif node.is_goal:
                color = COLOR_PURPLE
            elif agent and node == agent.current_position:
                color = COLOR_AGENT
            elif node.is_path:
                color = COLOR_GREEN
            elif node.is_visited:
                # Different colors for different algorithms
                color = COLOR_BLUE  # Default for A*
            elif node.is_frontier:
                color = COLOR_YELLOW
            
            # Draw cell
            pygame.draw.rect(surface, color, (x, y, CELL_SIZE, CELL_SIZE))
            
            # Draw border
            pygame.draw.rect(surface, COLOR_GRAY, (x, y, CELL_SIZE, CELL_SIZE), 1)


def draw_metrics(surface, metrics, algorithm, heuristic, dynamic_mode):
    """
    Draw performance metrics and settings
    
    Args:
        surface: Pygame surface
        metrics: Dictionary of metrics
        algorithm: Current algorithm name
        heuristic: Current heuristic name
        dynamic_mode: Boolean indicating if dynamic mode is enabled
    """
    y_offset = GRID_ROWS * CELL_SIZE + 10
    
    # Background for metrics area
    pygame.draw.rect(surface, COLOR_LIGHT_GRAY, 
                    (0, GRID_ROWS * CELL_SIZE, WINDOW_WIDTH, 150))
    
    # Settings
    draw_text(surface, f"Algorithm: {algorithm}", 10, y_offset, 24, COLOR_BLACK)
    draw_text(surface, f"Heuristic: {heuristic}", 10, y_offset + 30, 24, COLOR_BLACK)
    draw_text(surface, f"Dynamic Mode: {'ON' if dynamic_mode else 'OFF'}", 
             10, y_offset + 60, 24, COLOR_GREEN if dynamic_mode else COLOR_RED)
    
    # Metrics
    draw_text(surface, f"Nodes Visited: {metrics['nodes_visited']}", 
             350, y_offset, 24, COLOR_BLACK)
    draw_text(surface, f"Path Cost: {metrics['path_cost']}", 
             350, y_offset + 30, 24, COLOR_BLACK)
    draw_text(surface, f"Execution Time: {metrics['execution_time']:.2f} ms", 
             350, y_offset + 60, 24, COLOR_BLACK)
    
    if metrics['replan_count'] > 0:
        draw_text(surface, f"Re-plans: {metrics['replan_count']}", 
                 350, y_offset + 90, 24, COLOR_RED)
    
    # Status
    if metrics['reached_goal']:
        draw_text(surface, "GOAL REACHED!", 700, y_offset + 30, 32, COLOR_GREEN)


def draw_controls(surface):
    """
    Draw control instructions
    
    Args:
        surface: Pygame surface
    """
    y_offset = GRID_ROWS * CELL_SIZE + 100
    
    controls = [
        "A: A* | G: GBFS | M: Manhattan | E: Euclidean | D: Dynamic Mode | SPACE: Start | R: Reset | C: Clear Walls"
    ]
    
    draw_text(surface, controls[0], 10, y_offset, 18, COLOR_BLACK)


def draw_legend(surface):
    """
    Draw color legend (optional)
    
    Args:
        surface: Pygame surface
    """
    # This can be expanded if needed
    pass


def format_time(milliseconds):
    """
    Format time in milliseconds to readable string
    
    Args:
        milliseconds: Time in milliseconds
    
    Returns:
        Formatted string
    """
    if milliseconds < 1000:
        return f"{milliseconds:.2f} ms"
    else:
        seconds = milliseconds / 1000
        return f"{seconds:.2f} s"