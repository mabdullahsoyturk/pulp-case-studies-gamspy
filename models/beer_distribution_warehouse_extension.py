"""Beer distribution with a dummy bar that absorbs surplus supply (BeerDistributionProblemWarehouseExtension.py)."""

from _beer import build, optimize

SUPPLY = {"A": 1000, "B": 4000}
DEMAND = {"1": 500, "2": 900, "3": 1800, "4": 200, "5": 700, "D": 900}
COSTS = [[2, 4, 5, 2, 1, 0], [3, 1, 3, 2, 3, 0]]


def solve():
    model, route, _ = build(SUPPLY, DEMAND, COSTS)
    return {"objective": optimize(model), "route": route.toDict()}


if __name__ == "__main__":
    print(solve())
