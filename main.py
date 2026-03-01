"""
Main application file for Dynamic Pathfinding Agent
Handles GUI, user input, and simulation loop
"""

import pygame
import random
import sys
from grid import Grid
from agent import Agent
from algorithms import get_algorithm
from config import *
from utils import *


class PathfindingSimulator:
    """
    Main simulator class that handles the application
    """
    
    def __init__(self):
        """Initialize the simulator"""
        # Initialize Pygame
        pygame.init()
        
        # Create window
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Dynamic Pathfinding Agent - Real-Time Re-Planning")
        
        # Clock for FPS control
        self.clock = pygame.time.Clock()
        
        # Create grid
        self.grid = Grid(GRID_ROWS, GRID_COLS)
        
        # Set start and goal
        self.grid.set_start(*DEFAULT_START)
        self.grid.set_goal(*DEFAULT_GOAL)
        
        # Settings
        self.current_algorithm = DEFAULT_ALGORITHM
        self.current_heuristic = DEFAULT_HEURISTIC
        self.dynamic_mode = DEFAULT_DYNAMIC_MODE
        
        # Create agent
        self.agent = Agent(self.grid, self.current_algorithm, self.current_heuristic)
        
        # Simulation state
        self.state = "IDLE"  # IDLE, SEARCHING, MOVING, COMPLETE
        self.search_started = False
        
        # Mouse state for drawing walls
        self.mouse_pressed = False
        self.drawing_walls = True  # True = add walls, False = remove walls
        
        # Timing for agent movement
        self.last_move_time = 0
        
        # Generate initial random map
        self.grid.generate_random_obstacles(DEFAULT_OBSTACLE_DENSITY)
    
    def handle_events(self):
        """Handle user input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # Mouse events for drawing walls
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.mouse_pressed = True
                if event.button == 1:  # Left click
                    self.drawing_walls = True
                elif event.button == 3:  # Right click
                    self.drawing_walls = False
                self.handle_mouse_draw()
            
            elif event.type == pygame.MOUSEBUTTONUP:
                self.mouse_pressed = False
            
            elif event.type == pygame.MOUSEMOTION:
                if self.mouse_pressed:
                    self.handle_mouse_draw()
            
            # Keyboard events
            elif event.type == pygame.KEYDOWN:
                self.handle_keypress(event.key)
    
    def handle_mouse_draw(self):
        """Handle mouse drawing of walls"""
        if self.state != "IDLE":
            return
        
        mouse_pos = pygame.mouse.get_pos()
        grid_pos = get_grid_position(mouse_pos)
        
        if grid_pos:
            row, col = grid_pos
            self.grid.set_wall(row, col, self.drawing_walls)
    
    def handle_keypress(self, key):
        """
        Handle keyboard input
        
        Args:
            key: Pygame key constant
        """
        # Algorithm selection
        if key == pygame.K_a:
            self.current_algorithm = ALGORITHM_ASTAR
            self.agent.algorithm_name = self.current_algorithm
            print(f"Algorithm: {self.current_algorithm}")
        
        elif key == pygame.K_g:
            self.current_algorithm = ALGORITHM_GBFS
            self.agent.algorithm_name = self.current_algorithm
            print(f"Algorithm: {self.current_algorithm}")
        
        # Heuristic selection
        elif key == pygame.K_m:
            self.current_heuristic = HEURISTIC_MANHATTAN
            self.agent.heuristic_name = self.current_heuristic
            print(f"Heuristic: {self.current_heuristic}")
        
        elif key == pygame.K_e:
            self.current_heuristic = HEURISTIC_EUCLIDEAN
            self.agent.heuristic_name = self.current_heuristic
            print(f"Heuristic: {self.current_heuristic}")
        
        # Dynamic mode toggle
        elif key == pygame.K_d:
            self.dynamic_mode = not self.dynamic_mode
            print(f"Dynamic Mode: {'ON' if self.dynamic_mode else 'OFF'}")
        
        # Start search
        elif key == pygame.K_SPACE:
            if self.state == "IDLE":
                self.start_search()
        
        # Reset
        elif key == pygame.K_r:
            self.reset()
        
        # Clear walls
        elif key == pygame.K_c:
            if self.state == "IDLE":
                self.grid.clear_walls()
                print("Walls cleared")
    
    def start_search(self):
        """Start pathfinding search"""
        print(f"\nStarting search with {self.current_algorithm} using {self.current_heuristic}")
        
        # Initialize agent
        self.agent.initialize(self.grid.start)
        
        # Change state
        self.state = "SEARCHING"
        
        # Plan initial path
        result = self.agent.plan_path()
        
        if result.success:
            print(f"Path found! Length: {len(result.path)}, Nodes visited: {result.nodes_visited}")
            self.state = "MOVING"
            self.last_move_time = pygame.time.get_ticks()
        else:
            print("No path found!")
            self.state = "IDLE"
    
    def update_agent_movement(self):
        """Update agent movement and handle dynamic obstacles"""
        if self.state != "MOVING":
            return
        
        current_time = pygame.time.get_ticks()
        
        # Check if enough time has passed for next move
        if current_time - self.last_move_time < AGENT_MOVE_DELAY:
            return
        
        # Spawn dynamic obstacle
        if self.dynamic_mode:
            self.spawn_dynamic_obstacle()
        
        # Check if path is obstructed
        if self.agent.detect_path_obstruction():
            print("Path obstructed! Re-planning...")
            self.state = "SEARCHING"
            
            success = self.agent.replan()
            
            if success:
                print(f"Re-plan successful! New path length: {len(self.agent.planned_path)}")
                self.state = "MOVING"
            else:
                print("Re-planning failed! No path to goal.")
                self.state = "IDLE"
                return
        
        # Move agent
        can_continue = self.agent.move_to_next()
        
        if not can_continue:
            if self.agent.reached_goal:
                print("\n=== GOAL REACHED ===")
                metrics = self.agent.get_metrics()
                print(f"Total nodes visited: {metrics['nodes_visited']}")
                print(f"Final path cost: {metrics['path_cost']}")
                print(f"Total execution time: {metrics['execution_time']:.2f} ms")
                print(f"Re-plans: {metrics['replan_count']}")
                self.state = "COMPLETE"
            else:
                self.state = "IDLE"
        
        self.last_move_time = current_time
    
    def spawn_dynamic_obstacle(self):
        """Spawn a random obstacle during agent movement"""
        # Random chance
        if random.random() > DYNAMIC_OBSTACLE_PROBABILITY:
            return
        
        # Don't spawn on agent position or goal
        exclude = [(self.agent.current_position.row, self.agent.current_position.col),
                  (self.grid.goal.row, self.grid.goal.col)]
        
        result = self.grid.add_random_obstacle(exclude)
        
        if result:
            print(f"Dynamic obstacle spawned at {result}")
    
    def reset(self):
        """Reset the simulation"""
        print("\nResetting simulation...")
        
        # Reset grid search state
        self.grid.reset_search_state()
        
        # Reset agent
        self.agent.initialize(self.grid.start)
        
        # Reset state
        self.state = "IDLE"
        self.search_started = False
        
        print("Reset complete")
    
    def draw(self):
        """Draw everything on screen"""
        # Clear screen
        self.screen.fill(COLOR_WHITE)
        
        # Draw grid
        draw_grid(self.screen, self.grid, self.agent)
        
        # Draw metrics
        metrics = self.agent.get_metrics()
        draw_metrics(self.screen, metrics, self.current_algorithm, 
                    self.current_heuristic, self.dynamic_mode)
        
        # Draw controls
        draw_controls(self.screen)
        
        # Update display
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        print("=== Dynamic Pathfinding Agent ===")
        print("\nControls:")
        print("  A - Select A* algorithm")
        print("  G - Select Greedy Best-First Search")
        print("  M - Manhattan heuristic")
        print("  E - Euclidean heuristic")
        print("  D - Toggle Dynamic Mode")
        print("  SPACE - Start pathfinding")
        print("  R - Reset simulation")
        print("  C - Clear all walls")
        print("  Left Mouse - Draw walls")
        print("  Right Mouse - Erase walls")
        print("\nInitial map generated with 25% obstacles")
        print(f"Current: {self.current_algorithm} with {self.current_heuristic}")
        
        running = True
        while running:
            # Handle events
            self.handle_events()
            
            # Update agent movement
            self.update_agent_movement()
            
            # Draw
            self.draw()
            
            # Control FPS
            self.clock.tick(FPS)


def main():
    """Main entry point"""
    simulator = PathfindingSimulator()
    simulator.run()


if __name__ == "__main__":
    main()