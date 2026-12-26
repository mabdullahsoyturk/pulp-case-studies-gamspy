"""Whiskas blending problem, simplified formulation (WhiskasModel1.py).

Two ingredients; the chicken percentage is integer as in the original.
"""

import gamspy as gp


def solve():
    m = gp.Container()
    x1 = gp.Variable(m, "ChickenPercent", type="integer")
    x2 = gp.Variable(m, "BeefPercent", type="positive")
    x1.up[...] = 100  # implied by PercentagesSum

    percentages_sum = gp.Equation(m, "PercentagesSum", definition=x1 + x2 == 100)
    protein = gp.Equation(m, "ProteinRequirement", definition=0.100 * x1 + 0.200 * x2 >= 8.0)
    fat = gp.Equation(m, "FatRequirement", definition=0.080 * x1 + 0.100 * x2 >= 6.0)
    fibre = gp.Equation(m, "FibreRequirement", definition=0.001 * x1 + 0.005 * x2 <= 2.0)
    salt = gp.Equation(m, "SaltRequirement", definition=0.002 * x1 + 0.005 * x2 <= 0.4)

    model = gp.Model(
        m,
        "whiskas",
        equations=[percentages_sum, protein, fat, fibre, salt],
        problem="MIP",
        sense="min",
        objective=0.013 * x1 + 0.008 * x2,
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "ChickenPercent": x1.toValue(), "BeefPercent": x2.toValue()}


if __name__ == "__main__":
    print(solve())
