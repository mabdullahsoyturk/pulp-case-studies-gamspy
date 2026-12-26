"""Two-stage production planning for GemstoneTools (Two_stage_Stochastic_GemstoneTools.py)."""

import gamspy as gp
import pandas as pd

PRODUCTS = pd.DataFrame(
    {"steel": [1.5, 1], "molding": [1, 1], "assembly": [0.3, 0.5], "capacity": [15, 16]}, index=["wrenches", "pliers"]
)
SCENARIOS = pd.DataFrame(
    {"probability": 0.25, "wrenches": [160, 160, 90, 90], "pliers": [100] * 4, "assembly": [8, 10, 8, 10]},
    index=["0", "1", "2", "3"],
)
MOLDING_CAPACITY = 21
STEEL_PRICE = 58


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=PRODUCTS.index, description="products")
    s = gp.Set(m, "s", records=SCENARIOS.index, description="scenarios")
    steel = gp.Parameter(m, "steel", domain=i, records=PRODUCTS["steel"])
    molding = gp.Parameter(m, "molding", domain=i, records=PRODUCTS["molding"])
    assembly = gp.Parameter(m, "assembly", domain=i, records=PRODUCTS["assembly"])
    capacity = gp.Parameter(m, "capacity", domain=i, records=PRODUCTS["capacity"])
    prob = gp.Parameter(m, "prob", domain=s, records=SCENARIOS["probability"])
    price = gp.Parameter(m, "price", domain=[s, i], records=SCENARIOS[["wrenches", "pliers"]], uels_on_axes=True)
    cap_assembly = gp.Parameter(m, "cap_assembly", domain=s, records=SCENARIOS["assembly"])

    x = gp.Variable(m, "x", type="positive", domain=[s, i], description="production")
    x.up[s, i] = capacity[i]
    purchase = gp.Variable(m, "purchase", type="positive", description="steel bought in the first stage")

    steel_limit = gp.Equation(m, "steel_limit", domain=s)
    steel_limit[s] = gp.Sum(i, steel[i] * x[s, i]) <= purchase
    molding_limit = gp.Equation(m, "molding_limit", domain=s)
    molding_limit[s] = gp.Sum(i, molding[i] * x[s, i]) <= MOLDING_CAPACITY
    assembly_limit = gp.Equation(m, "assembly_limit", domain=s)
    assembly_limit[s] = gp.Sum(i, assembly[i] * x[s, i]) <= cap_assembly[s]

    model = gp.Model(
        m,
        "gemstone",
        equations=m.getEquations(),
        problem="LP",
        sense="max",
        objective=gp.Sum([s, i], prob[s] * price[s, i] * x[s, i]) - STEEL_PRICE * purchase,
    )
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "purchase": purchase.toValue(), "x": x.toDict()}


if __name__ == "__main__":
    print(solve())
