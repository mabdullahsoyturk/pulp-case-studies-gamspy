"""Beer distribution with a dummy warehouse for unmet demand (BeerDistributionProblemCompetitorExtension.py)."""

from _beer import build, optimize

SUPPLY = {"A": 1000, "B": 4000, "C": 100}
DEMAND = {"1": 500, "2": 900, "3": 1800, "4": 200, "5": 700}
COSTS = [[2, 4, 5, 2, 1], [3, 1, 3, 2, 3], [0, 0, 0, 0, 0]]


def solve():
    model, route, _ = build(SUPPLY, DEMAND, COSTS)
    return {"objective": optimize(model), "route": route.toDict()}


if __name__ == "__main__":
    print(solve())
