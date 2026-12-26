"""Data, pattern enumeration and the cutting model shared by the sponge roll examples."""

import gamspy as gp

ROLL_LENGTH = 20
ROLL_COST = 1
TRIM_VALUE = 0.04
ROLLS = {"5": (150, 0.25), "7": (200, 0.33), "9": (300, 0.40)}  # length: demand, surplus price


def trim(pattern):
    return ROLL_LENGTH - sum(int(length) * count for length, count in zip(ROLLS, pattern))


def all_patterns(remaining=ROLL_LENGTH, lengths=(5, 7, 9)):
    """Enumerate every combination of cuts that fits on one roll."""
    if not lengths:
        return [()]
    first, rest = lengths[0], lengths[1:]
    return [
        (count, *tail)
        for count in range(remaining // first + 1)
        for tail in all_patterns(remaining - count * first, rest)
    ]


def solve_cutting(patterns, integer=True):
    """Minimize roll cost net of surplus and trim sales. `patterns` maps names to cut counts."""
    m = gp.Container()
    p = gp.Set(m, "p", records=list(patterns), description="patterns")
    r = gp.Set(m, "r", records=list(ROLLS), description="roll lengths")
    cuts = gp.Parameter(
        m, "cuts", domain=[p, r], records=[(k, j, v) for k, pat in patterns.items() for j, v in zip(ROLLS, pat)]
    )
    trims = gp.Parameter(m, "trims", domain=p, records=[(k, trim(pat)) for k, pat in patterns.items()])
    demand = gp.Parameter(m, "demand", domain=r, records=[(k, v[0]) for k, v in ROLLS.items()])
    price = gp.Parameter(m, "price", domain=r, records=[(k, v[1]) for k, v in ROLLS.items()])

    kind = "integer" if integer else "positive"
    use = gp.Variable(m, "use", type=kind, domain=p)
    surplus = gp.Variable(m, "surplus", type=kind, domain=r)

    minimum = gp.Equation(m, "minimum", domain=r)
    minimum[r] = gp.Sum(p, cuts[p, r] * use[p]) - surplus[r] >= demand[r]

    cost = gp.Sum(p, (ROLL_COST - TRIM_VALUE * trims[p]) * use[p]) - gp.Sum(r, price[r] * surplus[r])
    model = gp.Model(m, "cutting", equations=[minimum], problem="MIP" if integer else "LP", sense="min", objective=cost)
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return model.objective_value, use.toDict(), {} if integer else minimum.toDict("marginal")
