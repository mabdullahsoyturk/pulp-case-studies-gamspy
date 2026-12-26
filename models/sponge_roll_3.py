"""Sponge roll problem over all enumerated patterns (SpongeRollProblem3.py)."""

from _sponge import all_patterns, solve_cutting


def solve():
    patterns = {f"P{n}": pat for n, pat in enumerate(all_patterns())}
    objective, use, _ = solve_cutting(patterns)
    return {"objective": objective, "n_patterns": len(patterns), "use": use}


if __name__ == "__main__":
    print(solve())
