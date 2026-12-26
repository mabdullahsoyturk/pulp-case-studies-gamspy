"""Computer plant location problem with fixed costs (ComputerPlantProblem.py)."""

import gamspy as gp

PLANTS = {  # supply, fixed cost
    "San Francisco": (1700, 70000),
    "Los Angeles": (2000, 70000),
    "Phoenix": (1700, 65000),
    "Denver": (2000, 70000),
}
DEMAND = {"San Diego": 1700, "Barstow": 1000, "Tucson": 1500, "Dallas": 1200}
COSTS = [[5, 3, 2, 6], [4, 7, 8, 10], [6, 5, 3, 8], [9, 8, 6, 5]]


def solve():
    m = gp.Container()
    p = gp.Set(m, "p", records=list(PLANTS))
    s = gp.Set(m, "s", records=list(DEMAND))
    supply = gp.Parameter(m, "supply", domain=p, records=[(k, v[0]) for k, v in PLANTS.items()])
    fixed = gp.Parameter(m, "fixed", domain=p, records=[(k, v[1]) for k, v in PLANTS.items()])
    demand = gp.Parameter(m, "demand", domain=s, records=list(DEMAND.items()))
    cost = gp.Parameter(
        m, "cost", domain=[p, s], records=[(i, j, v) for i, row in zip(PLANTS, COSTS) for j, v in zip(DEMAND, row)]
    )

    flow = gp.Variable(m, "flow", type="integer", domain=[p, s])
    flow.up[p, s] = supply[p]
    build = gp.Variable(m, "build", type="binary", domain=p)

    out_of_plant = gp.Equation(m, "out_of_plant", domain=p)
    out_of_plant[p] = gp.Sum(s, flow[p, s]) <= supply[p] * build[p]
    into_store = gp.Equation(m, "into_store", domain=s)
    into_store[s] = gp.Sum(p, flow[p, s]) >= demand[s]

    model = gp.Model(
        m,
        "computer_plant",
        equations=[out_of_plant, into_store],
        problem="MIP",
        sense="min",
        objective=gp.Sum([p, s], cost[p, s] * flow[p, s]) + gp.Sum(p, fixed[p] * build[p]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "build": build.toDict()}


if __name__ == "__main__":
    print(solve())
