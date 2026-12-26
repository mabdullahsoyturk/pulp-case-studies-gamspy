"""Run the original PuLP examples and record their results in oracle/expected.json.

    python oracle/run_reference.py <checkout of coin-or/pulp>

The scripts are executed unmodified from the checkout, in a scratch directory
because they write .lp files. LpProblem.solve is wrapped to record the results.
"""

import contextlib
import io
import json
import os
import random
import sys
import tempfile
from pathlib import Path

import pulp

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = Path(sys.argv[1]).resolve()

SOURCES = {  # model file: (upstream script, results to record)
    "whiskas_1": ("WhiskasModel1", ["objective", "ChickenPercent", "BeefPercent"]),
    "whiskas_2": ("WhiskasModel2", ["objective"]),
    "beer_distribution": ("BeerDistributionProblem", ["objective"]),
    "beer_distribution_warehouse_extension": ("BeerDistributionProblemWarehouseExtension", ["objective"]),
    "beer_distribution_competitor_extension": ("BeerDistributionProblemCompetitorExtension", ["objective"]),
    "beer_distribution_resolve": ("BeerDistributionProblem_resolve", ["objectives"]),
    "american_steel": ("AmericanSteelProblem", ["objective"]),
    "computer_plant": ("ComputerPlantProblem", ["objective"]),
    "furniture": ("furniture", ["objective"]),
    "sponge_roll_1": ("SpongeRollProblem1", ["objective"]),
    "sponge_roll_2": ("SpongeRollProblem2", ["objective"]),
    "sponge_roll_3": ("SpongeRollProblem3", ["objective"]),
    "sponge_roll_4": ("SpongeRollProblem4", ["objective"]),
    "sponge_roll_5_column_generation": ("SpongeRollProblem5", ["objective"]),
    "sudoku_1": ("Sudoku1", ["grid"]),
    "sudoku_2": ("Sudoku2", ["n_solutions", "grids"]),
    "gemstone_two_stage": ("Two_stage_Stochastic_GemstoneTools", ["objective"]),
    "wedding": ("wedding", ["objective"]),
    "wedding_initial": ("wedding_initial", ["objective"]),
    "test_1_small_lp": ("test1", ["objective", "x", "y", "z"]),
    "test_2_todd_knapsack": ("test2", ["objective"]),
    "test_3_unit_commitment": ("test3", ["objective"]),
    "test_4_two_stage_planning": ("test4", ["objective"]),
    "test_5_market_split": ("test5", ["objective"]),
    "test_7_sensitivity": ("test7", ["objective", "reduced_cost", "shadow_price"]),
}

solves = []  # one dict per successful solve of the running script
original_solve = pulp.LpProblem.solve


def recording_solve(self, solver=None, **kwargs):
    # CBC is not bundled with PuLP 4, so HiGHS solves every script to a zero gap.
    stats = original_solve(self, pulp.HiGHS(msg=False, gapRel=0), **kwargs)
    objective = pulp.value(self.objective) if self.objective is not None else None
    if stats.has_solution:
        solves.append({"objective": objective, "problem": self, **{v.name: v.varValue for v in self.variables()}})
    return stats


def sudoku_grid(solution):
    digits = range(1, 10)
    return [
        "".join(str(v) for c in digits for v in digits if (solution[f"Choice_{v}_{r}_{c}"] or 0) > 0.5) for r in digits
    ]


def collect(keys):
    last = solves[-1]
    out = {}
    for key in keys:
        if key == "objectives":
            out[key] = [s["objective"] for s in solves]
        elif key == "grid":
            out[key] = sudoku_grid(last)
        elif key == "n_solutions":
            out[key] = len(solves)
        elif key == "grids":
            out[key] = sorted(sudoku_grid(s) for s in solves)
        elif key == "reduced_cost":
            out[key] = {v.name: v.dj for v in last["problem"].variables()}
        elif key == "shadow_price":
            out[key] = {c.name: c.pi for c in last["problem"].constraints()}
        else:
            out[key] = last[key]
    return out


def main():
    pulp.LpProblem.solve = recording_solve
    sys.path.insert(0, str(UPSTREAM))
    path = ROOT / "oracle" / "expected.json"
    cases = {}
    os.chdir(tempfile.mkdtemp())
    for model, (script, keys) in SOURCES.items():
        solves.clear()
        random.seed(0)
        with contextlib.redirect_stdout(io.StringIO()):
            namespace = __import__(f"examples.{script}", fromlist=["*"])
        cases[f"models/{model}.py"] = {
            "source": f"examples/{script}.py",
            "kind": "executed",
            "expected": collect(keys),
        }
        if script == "test4":
            data = {k: getattr(namespace, k) for k in ("B", "c", "d", "q", "delta")}
            (ROOT / "data" / "test4.json").write_text(json.dumps(data) + "\n")
        if script == "test5":
            (ROOT / "data" / "test5.json").write_text(json.dumps({"d": namespace.d}) + "\n")
        print(model, cases[f"models/{model}.py"]["expected"])
    path.write_text(json.dumps(cases, indent=2) + "\n")


main()
