import os
import time
from multiprocessing import Value
from pathlib import Path

import vim


def make_lock():
    m = {}
    selection = (100 // 4) + 1
    board = [[" ".rjust(2) for _ in range(selection)] for _ in range(selection)]

    for i in range(selection):
        board[0][i] = str(i).rjust(2)
        m[str(i)] = (0, i * 3)

    index = selection
    for i in range(1, selection):
        board[i][selection - 1] = str(index).rjust(2)
        m[str(index)] = (i, (selection - 1) * 3)
        index = index + 1

    for i in range(1, selection):
        board[selection - 1][(selection - i) - 1] = str(index).rjust(2)
        m[str(index)] = (selection - 1, ((selection - i) - 1) * 3)
        index += 1

    for i in range(1, selection - 1):
        board[(selection - i) - 1][0] = str(index).rjust(2)
        m[str(index)] = ((selection - i) - 1, 0)
        index += 1

    board_str = [" ".join(r) for r in board]

    vim.current.buffer[:] = board_str
    vim.vars["lock_map"] = m
    return


def day_one_part_one():
    input_path = os.getenv("INPUT_PATH", None)
    # input_path = "input.txt"
    if input_path == None:
        raise RuntimeError("INPUT_PATH ENV is not set, please read README.md")
    m = vim.vars["lock_map"]
    current = 50
    row, col = m[str(current)]
    vim.current.window.cursor = (row + 1, col)
    pass_through = 0
    with open(input_path) as file:
        for line in file.readlines():
            old_current = current
            if line.startswith("R"):
                current = (current + int(line[1:])) % 100
            else:
                current = (current - int(line[1:])) % 100

            print(old_current, current)

            while old_current != current:
                row, col = m[str(old_current)]
                vim.current.window.cursor = (row + 1, col)

                # takes two
                num_str = f"{old_current:>2}"
                # highligh by location
                vim.command(f"match Search /\\%{row + 1}l\\%{col + 1}c{num_str}/")
                vim.command("redraw")
                if old_current < current:
                    old_current += 1
                else:
                    old_current -= 1
                time.sleep(0.05)

            if current == 0:
                pass_through = pass_through + 1
    file.close()
    vim.current.buffer[:] = ["Answer", str(pass_through)]
    return


if __name__ == "__main__":
    make_lock()
    day_one_part_one()
