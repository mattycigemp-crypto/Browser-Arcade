import random

class Room:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.doors = []
        
def generate_dungeon(width=10, height=10, num_rooms=15):
    print("Generating Procedural Dungeon...\n")
    
    # Initialize empty grid
    grid = [['#' for _ in range(width)] for _ in range(height)]
    
    # Start in the middle
    start_x, start_y = width // 2, height // 2
    grid[start_y][start_x] = 'S' # Start
    rooms = [(start_x, start_y)]
    
    for _ in range(num_rooms - 1):
        if not rooms:
            break
        
        # Pick a random existing room to expand from
        base_x, base_y = random.choice(rooms)
        
        # Pick a random direction
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        dx, dy = random.choice(directions)
        
        new_x, new_y = base_x + dx, base_y + dy
        
        # Check bounds
        if 1 <= new_x < width - 1 and 1 <= new_y < height - 1:
            if grid[new_y][new_x] == '#':
                grid[new_y][new_x] = '.' # Empty floor
                rooms.append((new_x, new_y))
    
    # Mark the last created room as the Boss/Exit
    if len(rooms) > 1:
        end_x, end_y = rooms[-1]
        grid[end_y][end_x] = 'E' # Exit
        
    # Print the grid
    for row in grid:
        print(" ".join(row))

    print("\nKey: S = Start, E = Exit, . = Floor, # = Wall")

if __name__ == "__main__":
    generate_dungeon(15, 15, 30)
