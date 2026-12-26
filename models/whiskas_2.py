"""Whiskas blending problem, full formulation (WhiskasModel2.py)."""

import gamspy as gp
import pandas as pd

INGREDIENTS = ["CHICKEN", "BEEF", "MUTTON", "RICE", "WHEAT", "GEL"]
COSTS = [0.013, 0.008, 0.010, 0.002, 0.005, 0.001]
CONTENT = pd.DataFrame(
    {
        "protein": [0.100, 0.200, 0.150, 0.000, 0.040, 0.000],
        "fat": [0.080, 0.100, 0.110, 0.010, 0.010, 0.000],
        "fibre": [0.001, 0.005, 0.003, 0.100, 0.150, 0.000],
        "salt": [0.002, 0.005, 0.007, 0.002, 0.008, 0.000],
    },
    index=INGREDIENTS,
)


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=INGREDIENTS, description="ingredients")
    n = gp.Set(m, "n", records=CONTENT.columns, description="nutrients")
    cost = gp.Parameter(m, "cost", domain=i, records=list(zip(INGREDIENTS, COSTS)))
    content = gp.Parameter(m, "content", domain=[i, n], records=CONTENT, uels_on_axes=True)
    low = gp.Parameter(m, "low", domain=n, records=[("protein", 8.0), ("fat", 6.0)])
    high = gp.Parameter(m, "high", domain=n, records=[("fibre", 2.0), ("salt", 0.4)])

    x = gp.Variable(m, "x", type="positive", domain=i, description="percentage of each ingredient")

    total = gp.Equation(m, "total")
    total[...] = gp.Sum(i, x[i]) == 100
    minimum = gp.Equation(m, "minimum", domain=n)
    minimum[n].where[low[n]] = gp.Sum(i, content[i, n] * x[i]) >= low[n]
    maximum = gp.Equation(m, "maximum", domain=n)
    maximum[n].where[high[n]] = gp.Sum(i, content[i, n] * x[i]) <= high[n]

    model = gp.Model(
        m, "whiskas", equations=m.getEquations(), problem="LP", sense="min", objective=gp.Sum(i, cost[i] * x[i])
    )
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "x": x.toDict()}


if __name__ == "__main__":
    print(solve())
