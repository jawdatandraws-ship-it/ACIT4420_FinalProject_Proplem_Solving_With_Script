# jawdat_CourierOptimizer

A modular Python tool to build a simple courier route for Oslo from a CSV of deliveries.  
It validates input rows, computes great-circle distances (Haversine, R=6371 km), and constructs a route using a greedy, urgency-weighted heuristic.  
Outputs include `route.csv`, logs, and (optionally) a route plot and per-step metrics.

---

## Features
- **Modes**: `car` (50 km/h, 4 NOK/km, 120 g/km), `bicycle` (15 km/h, 0, 0), `walking` (5 km/h, 0, 0).
- **Objectives**: minimise `time`, `cost`, or `co2` (the chosen objective guides selection; all totals are still reported).
- **Validation**: regex + type/range checks; invalid rows are skipped, logged, and written to `rejected.csv`.
- **Urgency handling**: multipliers High=0.6, Medium=1.0, Low=1.2 (+ small step penalty to avoid postponing stops).
- **Logging & timing**: structured `run.log` and a timing decorator around the optimiser.
- **Optional plotting**: save `route_plot.png` when `--plot` is passed.

> **Dependencies**: core pipeline uses the Python stdlib; **optional** features use:
> - Plotting: `matplotlib`
> - Tests: `pytest`

---

## Installation

Create/activate a virtualenv, then install in editable mode:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows PowerShell

pip install -U pip setuptools wheel editables
pip install -e .
```

If you plan to plot or run tests:

```bash
pip install matplotlib pytest
```

---

## Input data

Place your CSV at `data/deliveries.csv` with the header:

```
customer,latitude,longitude,priority,weight_kg
```

**Validation rules**
- `priority`: `^(High|Medium|Low)$`
- `latitude` in `[-90, 90]`, `longitude` in `[-180, 180]`
- `weight_kg` is non-negative
- `customer` is nonempty printable text

Invalid rows are logged and written to `rejected.csv` in the output directory.

---

## Quick start (Python script)

```bash
python jawdat_main.py   --input data/deliveries.csv   --depot-lat 59.9139 --depot-lon 10.7522   --mode car --objective time   --outdir outputs
```

**Outputs**
- `outputs/route.csv` – ordered stops with per-leg and cumulative metrics
- `outputs/run.log` – parameters, timing, warnings
- `outputs/rejected.csv` – only if any rows were invalid
- `outputs/metrics.csv` – if `--metrics metrics.csv` is supplied
- `outputs/route_plot.png` – if `--plot` is supplied

---

## Console script (recommended)

After `pip install -e .`, you can run:

```bash
jawdat-courier --input data/deliveries.csv   --depot-lat 59.9139 --depot-lon 10.7522   --mode car --objective time   --outdir outputs --plot
```

**Other scenarios (used in the report):**

```bash
# Bicycle / cost (zero marginal cost & CO2)
jawdat-courier --input data/deliveries.csv   --depot-lat 59.9139 --depot-lon 10.7522   --mode bicycle --objective cost   --outdir outputs_bike --plot

# Walking / CO2 (zero emissions in this model)
jawdat-courier --input data/deliveries.csv   --depot-lat 59.9139 --depot-lon 10.7522   --mode walking --objective co2   --outdir outputs_walk --plot
```

Run `jawdat-courier --help` to see all options.

---

## Testing (optional)

```bash
pytest -q
```

---

## Project layout

```
jawdat_CourierOptimizer/
├─ jawdat_main.py                 # Script entry
├─ jawdat_CourierOptimizer/
│  ├─ __init__.py
│  ├─ jawdat_cli.py               # CLI (argparse)
│  ├─ jawdat_optimizer.py         # Greedy, urgency-weighted route construction
│  ├─ jawdat_utils.py             # Haversine, CSV I/O, validation
│  ├─ jawdat_models.py            # @dataclass Delivery/Mode
│  ├─ jawdat_decorators.py        # timing decorator
│  ├─ jawdat_logging.py           # shared logger
│  ├─ jawdat_meta.py              # dynamic methods (metaprogramming)
│  └─ jawdat_plot.py              # optional matplotlib plot
├─ data/deliveries.csv
├─ tests/                         # pytest basic checks
├─ pyproject.toml
└─ README.md
```

---

## Troubleshooting

- **Editable install issues** (missing `__editable__...finder`, imports fail):  
  Delete stale `__editable__*.pth` files from `.venv/site-packages`, then:
  ```bash
  pip install -U pip setuptools wheel editables
  pip install -e .
  ```
- **Plotting not available**:  
  `pip install matplotlib` and rerun with `--plot`.

---

## License

Academic/educational use. If you plan to reuse commercially, please add an explicit license file (e.g., MIT).
Jawdat Andraous
