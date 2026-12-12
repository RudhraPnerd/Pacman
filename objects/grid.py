DIRECTION_VECTORS = {"right": (1, 0), "left": (-1, 0), "up": (0, -1), "down": (0, 1)}
OPPOSITE = {"right": "left", "left": "right", "up": "down", "down": "up"}
WALLS = "#-"
def blocked(maze, col, row, direction, through_door=False):
    dx, dy = DIRECTION_VECTORS[direction]
    next_col, next_row = col + dx, row + dy
    if not 0 <= next_row < len(maze):
        return True
    if not 0 <= next_col < len(maze[0]):
        return dy != 0
    tile = maze[next_row][next_col]
    if tile == "-":
        return not through_door
    return tile in WALLS