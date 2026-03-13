from csv_reader import read_matrix
from utils import actions
from node import Node


maze = read_matrix("./matrix.csv")

start = (0, 1)
goal = (1, 0)


final_path = []


def dfs(maze, start, goal):

    frontier = [start]
    visited = []

    # TODO: implement path

    while frontier:
        current_pos = frontier.pop(0)

        if current_pos == goal:
            return "Found"

        possible_moves = actions(maze, current_pos)

        visited.append(current_pos)
        frontier = [move for move in possible_moves if move not in visited] + frontier

    return "Not found"


path = dfs(maze, start, goal)

print(path)
