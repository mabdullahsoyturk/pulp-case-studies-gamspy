"""Sudoku with a unique solution (Sudoku1.py)."""

import gamspy as gp
from _sudoku import build, grid

GIVENS = [
    (5, 1, 1), (6, 2, 1), (8, 4, 1), (4, 5, 1), (7, 6, 1), (3, 1, 2), (9, 3, 2), (6, 7, 2), (8, 3, 3), (1, 2, 4),
    (8, 5, 4), (4, 8, 4), (7, 1, 5), (9, 2, 5), (6, 4, 5), (2, 6, 5), (1, 8, 5), (8, 9, 5), (5, 2, 6), (3, 5, 6),
    (9, 8, 6), (2, 7, 7), (6, 3, 8), (8, 7, 8), (7, 9, 8), (3, 4, 9), (1, 5, 9), (6, 6, 9), (5, 8, 9),
]  # fmt: skip


def solve():
    m, _, x = build(GIVENS)
    model = gp.Model(m, "sudoku", equations=m.getEquations(), problem="MIP", sense="feasibility")
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"grid": grid(x)}


if __name__ == "__main__":
    print("\n".join(solve()["grid"]))
