"""Market split problem of Cornuejols and Dawande (test5.py).

The original draws a new random instance on every run. One instance, drawn with
the original code and seed 0, is stored in data/test5.json.
"""

import json
from pathlib import Path

import gamspy as gp
import numpy as np

DATA = json.loads((Path(__file__).parent.parent / "data" / "test5.json").read_text())


def solve():
    d_values = np.array(DATA["d"])
    m = gp.Container()
    j = gp.Set(m, "j", records=range(d_values.shape[0]))
    i = gp.Set(m, "i", records=range(d_values.shape[1]))
    d = gp.Parameter(m, "d", domain=[j, i], records=d_values)
    x = gp.Variable(m, "x", type="binary", domain=i)
    short = gp.Variable(m, "short", type="positive", domain=j)
    over = gp.Variable(m, "over", type="positive", domain=j)
    split = gp.Equation(m, "split", domain=j)
    split[j] = gp.Sum(i, d[j, i] * x[i]) + short[j] - over[j] == gp.Sum(i, d[j, i]) / 2
    model = gp.Model(
        m, "market_split", equations=[split], problem="MIP", sense="min", objective=gp.Sum(j, short[j] + over[j])
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value}


if __name__ == "__main__":
    print(solve())
