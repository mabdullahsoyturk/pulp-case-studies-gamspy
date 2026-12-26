"""Beer distribution re-solved while the demand of bar 1 grows (BeerDistributionProblem_resolve.py).

The original edits the right-hand side of one constraint; here the demand
parameter is updated between solves.
"""

from _beer import build, optimize
from beer_distribution import COSTS, DEMAND, SUPPLY


def solve():
    model, _, demand = build(SUPPLY, DEMAND, COSTS)
    objectives = []
    for value in range(500, 601, 10):
        demand["1"] = value
        objectives.append(optimize(model))
    return {"objectives": objectives}


if __name__ == "__main__":
    print(solve())
