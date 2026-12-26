"""Knapsack instance that is hard for branch and bound, due to M. J. Todd (test2.py)."""

from math import floor, log2

import gamspy as gp

N = 15


def solve():
    k = floor(log2(N))
    weights = [2 ** (k + N + 1) + 2 ** (k + N + 1 - j) + 1 for j in range(1, N + 1)]
    m = gp.Container()
    i = gp.Set(m, "i", records=range(N))
    a = gp.Parameter(m, "a", domain=i, records=list(enumerate(weights)))
    x = gp.Variable(m, "x", type="binary", domain=i)
    weight = gp.Sum(i, a[i] * x[i])
    capacity = gp.Equation(m, "capacity")
    capacity[...] = weight <= 0.5 * floor(sum(weights))
    model = gp.Model(m, "todd", equations=[capacity], problem="MIP", sense="max", objective=weight)
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value}


if __name__ == "__main__":
    print(solve())
