"""Transportation model shared by the beer distribution examples."""

import gamspy as gp


def build(supply, demand, costs):
    m = gp.Container()
    w = gp.Set(m, "w", records=list(supply), description="warehouses")
    b = gp.Set(m, "b", records=list(demand), description="bars")
    s = gp.Parameter(m, "supply", domain=w, records=list(supply.items()))
    d = gp.Parameter(m, "demand", domain=b, records=list(demand.items()))
    c = gp.Parameter(
        m, "cost", domain=[w, b], records=[(i, j, v) for i, row in zip(supply, costs) for j, v in zip(demand, row)]
    )
    route = gp.Variable(m, "route", type="integer", domain=[w, b])
    route.up[w, b] = s[w]

    out_of_warehouse = gp.Equation(m, "out_of_warehouse", domain=w)
    out_of_warehouse[w] = gp.Sum(b, route[w, b]) <= s[w]
    into_bar = gp.Equation(m, "into_bar", domain=b)
    into_bar[b] = gp.Sum(w, route[w, b]) >= d[b]

    model = gp.Model(
        m,
        "beer",
        equations=[out_of_warehouse, into_bar],
        problem="MIP",
        sense="min",
        objective=gp.Sum([w, b], c[w, b] * route[w, b]),
    )
    return model, route, d


def optimize(model):
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return model.objective_value
