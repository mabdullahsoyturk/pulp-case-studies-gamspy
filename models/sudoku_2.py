"""All solutions of an underdetermined sudoku (Sudoku2.py).

As in the original, each solution found is excluded with a cut and the model is
solved again until it becomes infeasible.
"""

import gamspy as gp
from _sudoku import build, grid
from sudoku_1 import GIVENS as ALL_GIVENS

GIVENS = ALL_GIVENS[:26]
MAX_SOLUTIONS = 100


def solve():
    m, (v, r, c), x = build(GIVENS)
    k = gp.Set(m, "k", records=range(MAX_SOLUTIONS), description="solutions")
    found = gp.Set(m, "found", domain=k)
    level = gp.Parameter(m, "level", domain=[k, v, r, c])
    exclude = gp.Equation(m, "exclude", domain=k)
    exclude[found[k]] = gp.Sum([v, r, c], level[k, v, r, c] * x[v, r, c]) <= 80
    model = gp.Model(m, "sudoku", equations=m.getEquations(), problem="MIP", sense="feasibility")

    grids = []
    for n in range(MAX_SOLUTIONS):
        model.solve()
        if model.status in (gp.ModelStatus.InfeasibleGlobal, gp.ModelStatus.IntegerInfeasible):
            break
        assert model.status == gp.ModelStatus.OptimalGlobal
        grids.append(grid(x))
        level[str(n), v, r, c] = gp.math.Round(x.l[v, r, c])
        found[str(n)] = True
    else:
        raise RuntimeError("increase MAX_SOLUTIONS")
    return {"n_solutions": len(grids), "grids": sorted(grids)}


if __name__ == "__main__":
    print(solve())
