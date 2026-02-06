
import pytest
from ja_board import JABoard
from ja_rules import ja_evolve_grid

def test_ja_load_pattern(tmp_path):
    p = tmp_path / "test_pattern.txt"
    p.write_text("size: 5x5\n0,0\n", encoding="utf-8")
    board = JABoard(5, 5)
    board.ja_load_pattern(str(p))
    assert board.grid[0][0] == 1

def test_ja_evolve_grid():
    grid = [[0,1,0], [0,1,0], [0,1,0]]
    new_grid = ja_evolve_grid(grid)
    assert new_grid[1][1] == 1

def test_ja_board_init():
    board = JABoard(10, 10)
    assert len(board.grid) == 10
    assert all(all(cell == 0 for cell in row) for row in board.grid)
