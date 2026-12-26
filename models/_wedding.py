"""Set partitioning model shared by both wedding seating examples."""

from itertools import combinations

import gamspy as gp

MAX_TABLES = 5
MAX_TABLE_SIZE = 4
GUESTS = "A B C D E F G I J K L M N O P Q R".split()


def build():
    tables = {"_".join(t): t for size in range(1, MAX_TABLE_SIZE + 1) for t in combinations(GUESTS, size)}
    m = gp.Container()
    t = gp.Set(m, "t", records=list(tables), description="possible tables")
    g = gp.Set(m, "g", records=GUESTS, description="guests")
    seated = gp.Set(m, "seated", domain=[t, g], records=[(k, guest) for k, table in tables.items() for guest in table])
    unhappiness = gp.Parameter(
        m, "unhappiness", domain=t, records=[(k, ord(table[-1]) - ord(table[0])) for k, table in tables.items()]
    )
    x = gp.Variable(m, "x", type="binary", domain=t)
    max_tables = gp.Equation(m, "max_tables")
    max_tables[...] = gp.Sum(t, x[t]) <= MAX_TABLES
    must_seat = gp.Equation(m, "must_seat", domain=g)
    must_seat[g] = gp.Sum(seated[t, g], x[t]) == 1
    model = gp.Model(
        m,
        "wedding",
        equations=[max_tables, must_seat],
        problem="MIP",
        sense="min",
        objective=gp.Sum(t, unhappiness[t] * x[t]),
    )
    return model, x, tables


def chosen(x):
    return sorted(k for k, level in x.toDict().items() if level > 0.5)
