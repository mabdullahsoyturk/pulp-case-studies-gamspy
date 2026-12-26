"""Sudoku model shared by both sudoku examples."""

import gamspy as gp

DIGITS = [str(n) for n in range(1, 10)]


def box(row, col):
    return str(3 * ((int(row) - 1) // 3) + (int(col) - 1) // 3 + 1)


def build(givens):
    """`givens` is a list of (value, row, column)."""
    m = gp.Container()
    v = gp.Set(m, "v", records=DIGITS, description="values")
    r = gp.Set(m, "r", records=DIGITS, description="rows")
    c = gp.Set(m, "c", records=DIGITS, description="columns")
    b = gp.Set(m, "b", records=DIGITS, description="boxes")
    in_box = gp.Set(m, "in_box", domain=[b, r, c], records=[(box(i, j), i, j) for i in DIGITS for j in DIGITS])

    x = gp.Variable(m, "x", type="binary", domain=[v, r, c])
    for val, row, col in givens:
        x.fx[str(val), str(row), str(col)] = 1

    one_value = gp.Equation(m, "one_value", domain=[r, c])
    one_value[r, c] = gp.Sum(v, x[v, r, c]) == 1
    once_per_row = gp.Equation(m, "once_per_row", domain=[v, r])
    once_per_row[v, r] = gp.Sum(c, x[v, r, c]) == 1
    once_per_column = gp.Equation(m, "once_per_column", domain=[v, c])
    once_per_column[v, c] = gp.Sum(r, x[v, r, c]) == 1
    once_per_box = gp.Equation(m, "once_per_box", domain=[v, b])
    once_per_box[v, b] = gp.Sum(in_box[b, r, c], x[v, r, c]) == 1
    return m, (v, r, c), x


def grid(x):
    cells = {(r, c): v for (v, r, c), level in x.toDict().items() if level > 0.5}
    return ["".join(cells[r, c] for c in DIGITS) for r in DIGITS]
