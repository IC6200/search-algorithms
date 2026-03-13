OBSTACLE = 1
PATH = 0

MOVE_UP = (0, -1)
MOVE_DOWN = (0, 1)
MOVE_LEFT = (-1, 0)
MOVE_RIGHT = (1, 0)


def move(pos, pos2):
    return tuple(x + y for x, y in zip(pos, pos2))


def is_obstacle(maze, movement):
    x, y = movement

    return maze[x][y] == OBSTACLE


def is_movement_in_rage(movement, width, height):
    x, y = movement

    # min value
    if x < 0 or y < 0:
        return False

    # max value
    if x >= width or y >= height:
        return False

    return True


def actions(maze, current_pos):
    max_rows = len(maze)
    max_colums = len(maze[0])

    up_move = move(current_pos, MOVE_UP)
    down_move = move(current_pos, MOVE_DOWN)
    left_move = move(current_pos, MOVE_LEFT)
    right_move = move(current_pos, MOVE_RIGHT)

    res = []

    for possible_movement in [up_move, down_move, left_move, right_move]:
        is_valid_movement = is_movement_in_rage(
            possible_movement, max_rows, max_colums
        ) and not is_obstacle(maze, possible_movement)

        if is_valid_movement:
            res.append(possible_movement)

    return res
