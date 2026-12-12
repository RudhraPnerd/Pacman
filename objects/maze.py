import pygame

def draw_maze(screen, maze, tile_size, theme):
    wall_color = theme["wall"]
    pellet_color = theme["pellet"]
    door_color = theme.get("door", (255, 184, 255))
    rows = len(maze)
    cols = len(maze[0]) if rows > 0 else 0
    for row in range(rows):
        for col in range(cols):
            cell = maze[row][col]
            x = col * tile_size
            y = row * tile_size
            if cell == "#":
                pygame.draw.rect(screen, wall_color, (x, y, tile_size, tile_size))

            elif cell == "-":
                door_height = max(4, tile_size // 6)
                door_y = y + (tile_size - door_height) // 2
                pygame.draw.rect(screen, door_color, (x, door_y, tile_size, door_height))

            elif cell == ".":
                center = (x + tile_size // 2, y + tile_size // 2)
                radius = max(2, tile_size // 10)
                pygame.draw.circle(screen, pellet_color, center, radius)

            elif cell == "o":
                center = (x + tile_size // 2, y + tile_size // 2)
                radius = max(5, tile_size // 4)
                pygame.draw.circle(screen, pellet_color, center, radius)

def eat_tile(maze, col, row):
    if not (0 <= row < len(maze) and 0 <= col < len(maze[0])):
        return None
    char = maze[row][col]
    if char in ".o":
        maze[row][col] = " "
        return char
    return None