"""Wedding seating as a set partitioning problem (wedding.py)."""

import gamspy as gp
from _wedding import build, chosen


def solve():
    model, x, tables = build()
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "n_possible_tables": len(tables), "tables": chosen(x)}


if __name__ == "__main__":
    print(solve())
