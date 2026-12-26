"""Sponge roll problem, class based version (SpongeRollProblem4.py).

The original repeats SpongeRollProblem3 with a `Pattern` class. The same is done
here: patterns are objects and the model is fed from their attributes.
"""

from dataclasses import dataclass

from _sponge import ROLLS, all_patterns, solve_cutting


@dataclass(frozen=True)
class Pattern:
    name: str
    cuts: tuple

    def __str__(self):
        return f"{self.name} = " + ", ".join(f"{n} x {length} cm" for n, length in zip(self.cuts, ROLLS))


def solve():
    patterns = [Pattern(f"P{n}", cuts) for n, cuts in enumerate(all_patterns())]
    objective, use, _ = solve_cutting({p.name: p.cuts for p in patterns})
    return {"objective": objective, "used": {str(p): use[p.name] for p in patterns if use[p.name] > 0.5}}


if __name__ == "__main__":
    print(solve())
