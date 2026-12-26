"""Two-stage stochastic selection of projects (test4.py).

The original draws a new random instance on every run. One instance, drawn with
the original code and seed 0, is stored in data/test4.json.
"""

import json
from pathlib import Path

import gamspy as gp
import numpy as np

DATA = json.loads((Path(__file__).parent.parent / "data" / "test4.json").read_text())


def solve():
    n, s = len(DATA["c"]), len(DATA["q"])
    m = gp.Container()
    i = gp.Set(m, "i", records=range(n), description="projects")
    j = gp.Set(m, "j", records=range(s), description="scenarios")
    c = gp.Parameter(m, "c", domain=i, records=np.array(DATA["c"]), description="first year cost")
    d = gp.Parameter(m, "d", domain=i, records=np.array(DATA["d"]), description="first year resources")
    q = gp.Parameter(m, "q", domain=[j, i], records=np.array(DATA["q"]), description="final earnings")
    delta = gp.Parameter(m, "delta", domain=[j, i], records=np.array(DATA["delta"]), description="second year use")

    x = gp.Variable(m, "x", type="binary", domain=i)
    y = gp.Variable(m, "y", type="binary", domain=[j, i])
    budget = gp.Equation(m, "budget", domain=j)
    budget[j] = gp.Sum(i, d[i] * x[i] + delta[j, i] * y[j, i]) <= DATA["B"]
    link = gp.Equation(m, "link", domain=[j, i])
    link[j, i] = y[j, i] <= x[i]

    model = gp.Model(
        m,
        "planning",
        equations=[budget, link],
        problem="MIP",
        sense="min",
        objective=gp.Sum(i, c[i] * x[i]) - gp.Sum([j, i], q[j, i] * y[j, i]) / s,
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "x": x.toDict()}


if __name__ == "__main__":
    print(solve())
