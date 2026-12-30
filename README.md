# Balancing Resource Utilization and Slice Dissatisfaction through Dynamic Soft Slicing for 6G Wireless Networks

[![Scientific Reports 2025](https://img.shields.io/badge/Scientific%20Reports-2025-146EAD)](https://doi.org/10.1038/s41598-025-06521-9)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![Optimization](https://img.shields.io/badge/Optimization-SCIP-16803C)](https://www.scipopt.org/)
[![DOI](https://img.shields.io/badge/DOI-10.1038%2Fs41598--025--06521--9-555555)](https://doi.org/10.1038/s41598-025-06521-9)

Research code associated with the paper by **Zeinab Sasan and Siavash Khorsandi**, published in *Scientific Reports*, volume 15, article 22987 (2025).

[Published article](https://www.nature.com/articles/s41598-025-06521-9) · [DOI](https://doi.org/10.1038/s41598-025-06521-9)

## Research overview

Dynamic soft slicing permits controlled allocation of unused resources across network slices. This work studies the balance between resource utilization and dissatisfaction caused by sharing, taking service demands, timing requirements and slice relationships into account. The repository provides optimization, genetic, greedy and hard-slicing implementations from the supplied research scripts.

```mermaid
flowchart TD
    A["Slice budgets and service requests"] --> B["Time windows and neighbor relationships"]
    B --> C["MILP optimization"]
    B --> D["Genetic algorithm"]
    B --> E["Greedy allocation"]
    B --> F["Hard-slicing baseline"]
    C --> G["Method-specific output"]
    D --> G
    E --> G
    F --> G
```

## Algorithms

| Script | Description |
| :--- | :--- |
| `algorithms/milp.py` | SCIP-based mixed-integer resource allocation; supplied version uses normalized objective terms |
| `algorithms/genetic_algorithm.py` | Population-based search with selection, crossover and mutation |
| `algorithms/greedy.py` | Greedy scheduling with soft resource sharing |
| `algorithms/hard_slicing.py` | Baseline constrained by nominal slice resource budgets |

## Example input workload

![Initial resource-time demands and nominal slice budgets](figures/input_workload.png)

The initial supplied scenario contains five slices, five users per slice, 40 resource units and 30 time slots. The graphic is calculated directly from the source input before timing transformations. It depicts aggregate resource-time demand and nominal budgets, not actual allocations or empirical performance.

## Getting started

### Requirements

Tested with Python 3.12.16 on Linux, PySCIPOpt 6.4.0, NumPy 2.6.0 and Matplotlib 3.10.8. Dependencies are pinned in `requirements.txt`. A compatible SCIP solver is required for PySCIPOpt; consult the [installation guide](https://pyscipopt.readthedocs.io/en/latest/install.html) when a compatible wheel is unavailable.

From the repository directory:

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```bash
python -m pip install -r requirements.txt
```

### Run an experiment

The runner uses a specified random seed, isolates the process, and records the script's original output and execution status. Each run writes a method-specific log and JSON metadata to `results/generated/` by default.

```bash
python run_experiment.py --method greedy --seed 42
python run_experiment.py --method hard --seed 42
python run_experiment.py --method ga --seed 42 --timeout 180
python run_experiment.py --method milp --seed 42 --timeout 600
```

For a quick MILP check using one request per slice:

```bash
python run_experiment.py --method milp-smoke --seed 42 --timeout 60
```

The check uses the same solver function with fewer requests and the same nominal slice and resource configuration. It is not a published experiment.

Regenerate the input diagram and run the static checks:

```bash
python scripts/plot_workload.py
python -m unittest discover -s tests -v
```

## Execution verification

| Script / scenario | Verification |
| :--- | :--- |
| Greedy, 25 users | Completed |
| Hard slicing, 25 users | Completed |
| Genetic algorithm, 25 users | Completed |
| MILP, 25 users | Started optimization; stopped by the runner's 45-second time limit before optimality was established |
| MILP smoke test, 5 users | Optimal solution obtained |

The [verification logs](results/verification/) record the runs with seed 42. The three static tests also passed.

**Interpretation:** these are execution checks, not a reconstruction of the paper's experimental results. The supplied scripts use different traffic-density settings, timing transformations, slice-neighbor patterns and objective weights or normalization; therefore their numerical outputs should not be used as a matched benchmark. The full MILP may require significantly longer to establish optimality.

## Repository layout

```text
soft-slicing-6g/
├── algorithms/
│   ├── milp.py
│   ├── genetic_algorithm.py
│   ├── greedy.py
│   └── hard_slicing.py
├── run_experiment.py
├── scripts/
│   ├── plot_workload.py
│   └── smoke_milp.py
├── figures/
│   └── input_workload.png
├── results/verification/
├── tests/test_inputs.py
├── requirements.txt
├── CITATION.cff
└── README.md
```

## Research code provenance

- The genetic and greedy scripts are preserved as supplied, with descriptive filenames.
- The MILP experiment entry point is guarded to allow importing its original solver function for the small smoke test; the core function is unchanged.
- The supplied hard-slicing file contained a damaged input literal. The missing entries were restored from the identical numerical workload in the other three supplied scripts, without adding the service-type field absent from the hard-slicing data. This repair should be confirmed by the author against the original intended instance before using it for new scientific comparisons.
- No changes were made to the resource-allocation functions or algorithmic objective formulations.

## Citation

```bibtex
@article{sasan2025softslicing,
  author  = {Sasan, Zeinab and Khorsandi, Siavash},
  title   = {Balancing resource utilization and slice dissatisfaction
             through dynamic soft slicing for 6G wireless networks},
  journal = {Scientific Reports},
  volume  = {15},
  pages   = {22987},
  year    = {2025},
  doi     = {10.1038/s41598-025-06521-9}
}
```
