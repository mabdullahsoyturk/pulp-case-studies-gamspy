"""Small LP with reduced costs, shadow prices and slacks (test7.py)."""

from test_1_small_lp import build


def solve():
    model, variables, equations = build()
    return {
        "objective": model.objective_value,
        "reduced_cost": {v.name: v.records["marginal"].item() for v in variables},
        "shadow_price": {e.name: e.records["marginal"].item() for e in equations},
    }


if __name__ == "__main__":
    print(solve())
