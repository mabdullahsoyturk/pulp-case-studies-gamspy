"""Small LP (test1.py)."""

import gamspy as gp


def build():
    m = gp.Container()
    x, y, z = (gp.Variable(m, name) for name in "xyz")
    x.lo[...], x.up[...] = 0, 4
    y.lo[...], y.up[...] = -1, 1
    z.lo[...] = 0
    c1 = gp.Equation(m, "c1", definition=x + y <= 5)
    c2 = gp.Equation(m, "c2", definition=x + z >= 10)
    c3 = gp.Equation(m, "c3", definition=-y + z == 7)
    model = gp.Model(m, "small", equations=[c1, c2, c3], problem="LP", sense="min", objective=x + 4 * y + 9 * z)
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return model, (x, y, z), (c1, c2, c3)


def solve():
    model, variables, _ = build()
    return {"objective": model.objective_value, **{v.name: v.toValue() for v in variables}}


if __name__ == "__main__":
    print(solve())
