"""Sponge roll cutting stock with three given patterns (SpongeRollProblem1.py)."""

import gamspy as gp

PATTERNS = {"A": (0, 1, 1), "B": (2, 1, 0), "C": (2, 0, 1)}
DEMAND = {"5": 150, "7": 200, "9": 300}


def solve():
    m = gp.Container()
    p = gp.Set(m, "p", records=list(PATTERNS))
    r = gp.Set(m, "r", records=list(DEMAND))
    cuts = gp.Parameter(
        m, "cuts", domain=[p, r], records=[(k, j, v) for k, pat in PATTERNS.items() for j, v in zip(DEMAND, pat)]
    )
    demand = gp.Parameter(m, "demand", domain=r, records=list(DEMAND.items()))
    use = gp.Variable(m, "use", type="integer", domain=p)
    enough = gp.Equation(m, "enough", domain=r)
    enough[r] = gp.Sum(p, cuts[p, r] * use[p]) >= demand[r]
    model = gp.Model(m, "cutting", equations=[enough], problem="MIP", sense="min", objective=gp.Sum(p, use[p]))
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "use": use.toDict()}


if __name__ == "__main__":
    print(solve())
