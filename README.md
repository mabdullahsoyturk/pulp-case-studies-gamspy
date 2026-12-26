# PuLP case studies in GAMSPy

GAMSPy translations of the [PuLP](https://github.com/coin-or/pulp) case studies
and of every script in its `examples` folder: blending, transportation, cutting
stock with column generation, two-stage planning, sudoku, set partitioning,
unit commitment and a few classic hard instances.

Translated from `coin-or/pulp` at commit `bb94f606f1852be1b977cd405cc99697fb079fb8`.
This is an independent adaptation, not affiliated with the PuLP authors.

## Usage

```sh
uv sync
uv run python models/whiskas_2.py   # run one model
uv run pytest -n auto               # compare every model with its reference value
```

All models run with the solvers bundled with GAMSPy (CPLEX). `wedding` and
`wedding_initial` have 3213 variables and need a full or academic GAMSPy license.

## How the translations are checked

Each model defines `solve()`, which returns its results. The test suite compares
them with `oracle/expected.json`, which was recorded by running the unmodified
PuLP scripts:

```sh
uv run --group oracle python oracle/run_reference.py <checkout of coin-or/pulp>
```

PuLP 4 no longer bundles CBC, so the reference runs use HiGHS with a zero gap.
Where a model has several optimal solutions, only the objective is compared.

`test4.py` and `test5.py` draw random data without a seed. One instance of each
was drawn with the original code and seed 0 and stored in `data/`.

## Models

| Model | Description | Translated from | Reference value |
|---|---|---|---|
| [american_steel](models/american_steel.py) | American Steel transshipment problem (AmericanSteelProblem.py). | `examples/AmericanSteelProblem.py` | executed |
| [beer_distribution](models/beer_distribution.py) | Beer distribution transportation problem (BeerDistributionProblem.py). | `examples/BeerDistributionProblem.py` | executed |
| [beer_distribution_competitor_extension](models/beer_distribution_competitor_extension.py) | Beer distribution with a dummy warehouse for unmet demand (BeerDistributionProblemCompetitorExtension.py). | `examples/BeerDistributionProblemCompetitorExtension.py` | executed |
| [beer_distribution_resolve](models/beer_distribution_resolve.py) | Beer distribution re-solved while the demand of bar 1 grows (BeerDistributionProblem_resolve.py). | `examples/BeerDistributionProblem_resolve.py` | executed |
| [beer_distribution_warehouse_extension](models/beer_distribution_warehouse_extension.py) | Beer distribution with a dummy bar that absorbs surplus supply (BeerDistributionProblemWarehouseExtension.py). | `examples/BeerDistributionProblemWarehouseExtension.py` | executed |
| [computer_plant](models/computer_plant.py) | Computer plant location problem with fixed costs (ComputerPlantProblem.py). | `examples/ComputerPlantProblem.py` | executed |
| [furniture](models/furniture.py) | Furniture manufacturing problem (furniture.py). | `examples/furniture.py` | executed |
| [gemstone_two_stage](models/gemstone_two_stage.py) | Two-stage production planning for GemstoneTools (Two_stage_Stochastic_GemstoneTools.py). | `examples/Two_stage_Stochastic_GemstoneTools.py` | executed |
| [sponge_roll_1](models/sponge_roll_1.py) | Sponge roll cutting stock with three given patterns (SpongeRollProblem1.py). | `examples/SpongeRollProblem1.py` | executed |
| [sponge_roll_2](models/sponge_roll_2.py) | Sponge roll problem with surplus and trim sales (SpongeRollProblem2.py). | `examples/SpongeRollProblem2.py` | executed |
| [sponge_roll_3](models/sponge_roll_3.py) | Sponge roll problem over all enumerated patterns (SpongeRollProblem3.py). | `examples/SpongeRollProblem3.py` | executed |
| [sponge_roll_4](models/sponge_roll_4.py) | Sponge roll problem, class based version (SpongeRollProblem4.py). | `examples/SpongeRollProblem4.py` | executed |
| [sponge_roll_5_column_generation](models/sponge_roll_5_column_generation.py) | Sponge roll problem by column generation (SpongeRollProblem5.py and CG.py). | `examples/SpongeRollProblem5.py` | executed |
| [sudoku_1](models/sudoku_1.py) | Sudoku with a unique solution (Sudoku1.py). | `examples/Sudoku1.py` | executed |
| [sudoku_2](models/sudoku_2.py) | All solutions of an underdetermined sudoku (Sudoku2.py). | `examples/Sudoku2.py` | executed |
| [test_1_small_lp](models/test_1_small_lp.py) | Small LP (test1.py). | `examples/test1.py` | executed |
| [test_2_todd_knapsack](models/test_2_todd_knapsack.py) | Knapsack instance that is hard for branch and bound, due to M. J. Todd (test2.py). | `examples/test2.py` | executed |
| [test_3_unit_commitment](models/test_3_unit_commitment.py) | Unit commitment with thermal units and a hydro reservoir (test3.py). | `examples/test3.py` | executed |
| [test_4_two_stage_planning](models/test_4_two_stage_planning.py) | Two-stage stochastic selection of projects (test4.py). | `examples/test4.py` | executed |
| [test_5_market_split](models/test_5_market_split.py) | Market split problem of Cornuejols and Dawande (test5.py). | `examples/test5.py` | executed |
| [test_7_sensitivity](models/test_7_sensitivity.py) | Small LP with reduced costs, shadow prices and slacks (test7.py). | `examples/test7.py` | executed |
| [wedding](models/wedding.py) | Wedding seating as a set partitioning problem (wedding.py). | `examples/wedding.py` | executed |
| [wedding_initial](models/wedding_initial.py) | Wedding seating started from a known solution (wedding_initial.py). | `examples/wedding_initial.py` | executed |
| [whiskas_1](models/whiskas_1.py) | Whiskas blending problem, simplified formulation (WhiskasModel1.py). | `examples/WhiskasModel1.py` | executed |
| [whiskas_2](models/whiskas_2.py) | Whiskas blending problem, full formulation (WhiskasModel2.py). | `examples/WhiskasModel2.py` | executed |

## License

MIT, as the original. The PuLP copyright notice is kept in [LICENSE](LICENSE).
The models were rewritten for GAMSPy; data and problem statements come from PuLP.
