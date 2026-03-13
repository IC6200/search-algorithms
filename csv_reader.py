import csv
import os


def read_matrix(filename="matrix.csv"):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, filename)

    matrix = []

    with open(file_path, "r", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            matrix.append([int(cell) if cell.strip() else 0 for cell in row])

    return matrix
