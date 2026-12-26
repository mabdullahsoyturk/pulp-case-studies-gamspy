"""Sponge roll problem with surplus and trim sales (SpongeRollProblem2.py)."""

from _sponge import solve_cutting


def solve():
    objective, use, _ = solve_cutting({"A": (0, 1, 1), "B": (2, 1, 0), "C": (2, 0, 1)})
    return {"objective": objective, "use": use}


if __name__ == "__main__":
    print(solve())
