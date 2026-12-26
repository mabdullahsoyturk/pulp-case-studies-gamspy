"""American Steel transshipment problem (AmericanSteelProblem.py)."""

import gamspy as gp

NODES = {  # supply, demand
    "Youngstown": (10000, 0),
    "Pittsburgh": (15000, 0),
    "Cincinatti": (0, 0),
    "Kansas City": (0, 0),
    "Chicago": (0, 0),
    "Albany": (0, 3000),
    "Houston": (0, 7000),
    "Tempe": (0, 4000),
    "Gary": (0, 6000),
}
ARCS = [  # from, to, cost, min, max
    ("Youngstown", "Albany", 0.5, 0, 1000),
    ("Youngstown", "Cincinatti", 0.35, 0, 3000),
    ("Youngstown", "Kansas City", 0.45, 1000, 5000),
    ("Youngstown", "Chicago", 0.375, 0, 5000),
    ("Pittsburgh", "Cincinatti", 0.35, 0, 2000),
    ("Pittsburgh", "Kansas City", 0.45, 2000, 3000),
    ("Pittsburgh", "Chicago", 0.4, 0, 4000),
    ("Pittsburgh", "Gary", 0.45, 0, 2000),
    ("Cincinatti", "Albany", 0.35, 1000, 5000),
    ("Cincinatti", "Houston", 0.55, 0, 6000),
    ("Kansas City", "Houston", 0.375, 0, 4000),
    ("Kansas City", "Tempe", 0.65, 0, 4000),
    ("Chicago", "Tempe", 0.6, 0, 2000),
    ("Chicago", "Gary", 0.12, 0, 4000),
]


def solve():
    m = gp.Container()
    n = gp.Set(m, "n", records=list(NODES))
    i, j = gp.Alias(m, "i", n), gp.Alias(m, "j", n)
    arc = gp.Set(m, "arc", domain=[n, n], records=[a[:2] for a in ARCS])
    supply = gp.Parameter(m, "supply", domain=n, records=[(k, v[0]) for k, v in NODES.items()])
    demand = gp.Parameter(m, "demand", domain=n, records=[(k, v[1]) for k, v in NODES.items()])
    cost = gp.Parameter(m, "cost", domain=[n, n], records=[(*a[:2], a[2]) for a in ARCS])
    low = gp.Parameter(m, "low", domain=[n, n], records=[(*a[:2], a[3]) for a in ARCS])
    high = gp.Parameter(m, "high", domain=[n, n], records=[(*a[:2], a[4]) for a in ARCS])

    flow = gp.Variable(m, "flow", type="integer", domain=[n, n])
    flow.lo[i, j].where[arc[i, j]] = low[i, j]
    flow.up[i, j].where[arc[i, j]] = high[i, j]

    conservation = gp.Equation(m, "conservation", domain=n)
    conservation[n] = supply[n] + gp.Sum(arc[i, n], flow[i, n]) >= demand[n] + gp.Sum(arc[n, j], flow[n, j])

    model = gp.Model(
        m,
        "american_steel",
        equations=[conservation],
        problem="MIP",
        sense="min",
        objective=gp.Sum(arc[i, j], cost[i, j] * flow[i, j]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "flow": flow.toDict()}


if __name__ == "__main__":
    print(solve())
