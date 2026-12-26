"""Unit commitment with thermal units and a hydro reservoir (test3.py)."""

from math import sin

import gamspy as gp

T_MAX, UNITS = 9, 5
D_MIN, D_MAX = 10.0, 150.0
THERMAL_MAX, HYDRO_MAX, INITIAL_STORAGE = 150.0, 100.0, 50.0


def solve():
    demands = [
        D_MIN + (D_MAX - D_MIN) * 0.5 + 0.5 * (D_MAX - D_MIN) * sin(4 * t * 2 * 3.1415 / T_MAX) for t in range(T_MAX)
    ]
    m = gp.Container()
    tt = gp.Set(m, "tt", records=range(T_MAX + 1), description="time points")
    t = gp.Set(m, "t", domain=tt, records=range(T_MAX), description="periods")
    i = gp.Set(m, "i", records=range(UNITS), description="thermal units")
    demand = gp.Parameter(m, "demand", domain=tt, records=list(enumerate(demands)))
    cost = gp.Parameter(m, "cost", domain=i, records=[(u, u + 1) for u in range(UNITS)])
    startup_cost = gp.Parameter(m, "startup_cost", domain=i, records=[(u, 100 * (u + 1)) for u in range(UNITS)])
    p_max, p_min = THERMAL_MAX / UNITS, THERMAL_MAX / (3 * UNITS)

    p = gp.Variable(m, "p", type="positive", domain=[tt, i], description="thermal production")
    d = gp.Variable(m, "d", type="binary", domain=[tt, i], description="unit is on")
    u = gp.Variable(m, "u", type="positive", domain=[tt, i], description="unit is started")
    s = gp.Variable(m, "s", type="positive", domain=tt, description="storage")
    s.fx["0"] = INITIAL_STORAGE

    upper = gp.Equation(m, "upper", domain=[tt, i])
    upper[t, i] = p[t, i] <= p_max * d[t, i]
    lower = gp.Equation(m, "lower", domain=[tt, i])
    lower[t, i] = p[t, i] >= p_min * d[t, i]
    start = gp.Equation(m, "start", domain=[tt, i])
    start[t, i] = u[t, i] >= d[t.lead(1), i] - d[t, i]
    hydro_lower = gp.Equation(m, "hydro_lower", domain=tt)
    hydro_lower[t] = s[t] - s[t.lead(1)] >= 0
    hydro_upper = gp.Equation(m, "hydro_upper", domain=tt)
    hydro_upper[t] = s[t] - s[t.lead(1)] <= HYDRO_MAX
    balance = gp.Equation(m, "balance", domain=tt)
    balance[t] = demand[t] == gp.Sum(i, p[t, i]) + s[t] - s[t.lead(1)]

    model = gp.Model(
        m,
        "unit_commitment",
        equations=m.getEquations(),
        problem="MIP",
        sense="min",
        objective=gp.Sum([t, i], cost[i] * p[t, i] + startup_cost[i] * u[t, i]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "storage": s.toDict()}


if __name__ == "__main__":
    print(solve())
