"""
Author: David Gonzalez-Velez
Game of Life with Python

TODO: Print Game of life with curses to center the game and ommit line width
"""

import curses
import random
from pprint import pprint
from time import sleep

# alive_char = "\u25a0"
ALIVE_CHAR = "\u25a0"
DEAD_CHAR = " "


class GameGrid:
    def __init__(self, size) -> None:
        self.grid = [[Cell() for i in range(size)] for j in range(size)]
        self.size = size

    def __str__(self):
        grid_string = ""
        for i, row in enumerate(self.grid):
            row = "".join([cell.state for cell in row])
            if i == self.size - 1:
                grid_string += row
            else:
                grid_string += row + "\n"
        return grid_string

    def pretty_print(self):
        pprint([[cell.state for cell in row] for row in self.grid])

    def initialize(self, seed=None):
        random.seed(seed)
        for i, _ in enumerate(self.grid):
            for j, _ in enumerate(self.grid):
                cell_state = random.randint(0, 1)
                if cell_state:
                    # self.grid[i][j] = "\u25a0"
                    self.grid[i][j].change()

    def new_gen(self):
        curr_grid = self.grid
        for i in range(self.size):
            for j in range(self.size):
                count = self.count_alive(i, j, curr_grid)
                if curr_grid[i][j].is_alive():
                    if count <= 1 or count >= 4:
                        self.grid[i][j].change()
                else:
                    if count == 3:
                        self.grid[i][j].change()

    def count_alive(self, row, col, grid):
        dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        count = 0
        for dx, dy in dirs:
            if is_valid(row + dx, col + dy, self.size):
                if grid[row + dx][col + dy].is_alive():
                    count += 1
        return count


class Cell:
    def __init__(self) -> None:
        # self.alive_char = "\u25a0"
        self.state = DEAD_CHAR

    def __str__(self) -> str:
        return self.state

    def change(self):
        if self.state == ALIVE_CHAR:
            self.state = DEAD_CHAR
        else:
            self.state = ALIVE_CHAR

    def is_alive(self):
        return self.state == ALIVE_CHAR


def is_valid(row, col, n):
    return row >= 0 and row < n and col >= 0 and col < n


grid = GameGrid(16)
grid.initialize()
# print(grid)
# grid.pretty_print()
for i in range(100):
    print(f"\r{grid}", end="", flush=True)
    print(f"\033[{grid.size - 1}A", end="")
    grid.new_gen()
    sleep(1)
