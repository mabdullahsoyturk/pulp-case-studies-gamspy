"""Sponge roll problem by column generation (SpongeRollProblem5.py and CG.py).

The LP master prices patterns; the integer subproblem searches for a pattern
with negative reduced cost. The final master is solved as an integer program.
"""

import gamspy as gp
from _sponge import ROLL_COST, ROLL_LENGTH, ROLLS, TRIM_VALUE, solve_cutting


def price_pattern(duals):
    m = gp.Container()
    r = gp.Set(m, "r", records=list(ROLLS))
    length = gp.Parameter(m, "length", domain=r, records=[(k, int(k)) for k in ROLLS])
    dual = gp.Parameter(m, "dual", domain=r, records=list(duals.items()))
    count = gp.Variable(m, "count", type="integer", domain=r)
    trim = gp.Variable(m, "trim", type="integer")
    equate = gp.Equation(m, "equate")
    equate[...] = gp.Sum(r, length[r] * count[r]) + trim == ROLL_LENGTH
    model = gp.Model(
        m,
        "pricing",
        equations=[equate],
        problem="MIP",
        sense="min",
        objective=ROLL_COST - TRIM_VALUE * trim - gp.Sum(r, dual[r] * count[r]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    values = count.toDict()
    return model.objective_value, tuple(round(values[k]) for k in ROLLS)


def solve():
    patterns = {"P0": (4, 0, 0), "P1": (0, 2, 0), "P2": (0, 0, 2)}
    while True:
        lp_objective, _, duals = solve_cutting(patterns, integer=False)
        reduced_cost, cuts = price_pattern(duals)
        if reduced_cost >= -1e-5:
            break
        patterns[f"P{len(patterns)}"] = cuts
    objective, use, _ = solve_cutting(patterns)
    return {"objective": objective, "lp_objective": lp_objective, "patterns": patterns, "use": use}


if __name__ == "__main__":
    print(solve())
