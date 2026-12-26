"""Furniture manufacturing problem (furniture.py)."""

import gamspy as gp

PROFIT = {"A": 100, "B": 150}
CAPACITY = {"Lathe": 40, "Polisher": 48}
ACTIVITY = [("Lathe", "A", 1), ("Lathe", "B", 2), ("Polisher", "A", 3), ("Polisher", "B", 1.5)]


def solve():
    m = gp.Container()
    c = gp.Set(m, "c", records=list(PROFIT), description="chairs")
    r = gp.Set(m, "r", records=list(CAPACITY), description="resources")
    profit = gp.Parameter(m, "profit", domain=c, records=list(PROFIT.items()))
    capacity = gp.Parameter(m, "capacity", domain=r, records=list(CAPACITY.items()))
    activity = gp.Parameter(m, "activity", domain=[r, c], records=ACTIVITY)
    x = gp.Variable(m, "x", type="positive", domain=c, description="number of chairs")
    limit = gp.Equation(m, "limit", domain=r)
    limit[r] = gp.Sum(c, activity[r, c] * x[c]) <= capacity[r]
    model = gp.Model(
        m, "furniture", equations=[limit], problem="LP", sense="max", objective=gp.Sum(c, profit[c] * x[c])
    )
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "x": x.toDict()}


if __name__ == "__main__":
    print(solve())
