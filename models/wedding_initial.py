"""Wedding seating started from a known solution (wedding_initial.py).

The original passes a warm start to CBC; here the variable levels are set and
CPLEX is told to use them as a MIP start.
"""

import gamspy as gp
from _wedding import build, chosen

START = ["M_N", "E_F_G", "A_B_C_D", "I_J_K_L", "O_P_Q_R"]


def solve():
    model, x, tables = build()
    x.l[x.domain[0]] = 0
    for table in START:
        x.l[table] = 1
    model.solve(solver="cplex", options=gp.Options(relative_optimality_gap=0), solver_options={"mipstart": 1})
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "n_possible_tables": len(tables), "tables": chosen(x)}


if __name__ == "__main__":
    print(solve())
