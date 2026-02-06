# JA Game of Life — Modular Python Project

A modular, testable implementation of Conway’s Game of Life with:

- **Modular design:** `JABoard` (state & I/O), rule **registry** (`ja_rules`), CLI (`ja_main`)
- **Metaprogramming:** utilities dynamically **attached** to classes (`ja_meta`)
- **Custom errors:** centralized in `ja_errors`
- **Regex parsing:** compact pattern files
- **File I/O:** ASCII **logs** and coordinate **snapshots**
- **Tests (optional):** `pytest` suite

This project satisfies the course Part II requirements (modules, I/O, metaprogramming, custom errors, regex, tests).

---

## 1) Project structure

```
GameOfLife_JA/
├── patterns/
│   ├── glider.txt
│   └── test_pattern.txt
├── ja_board.py        # JABoard: state, I/O, pattern load, snapshots, stepping
├── ja_errors.py       # custom exception types
├── ja_main.py         # CLI entrypoint
├── ja_meta.py         # metaprogramming attach (pretty-print, etc.)
├── ja_rules.py        # rule registry + built-in rules (conway, highlife)
├── ja_test_project.py # optional pytest tests
└── README.md
```

---

## 2) Requirements

- Python **3.9+** (tested on macOS with 3.9)
- No runtime third-party deps
- For tests: `pytest` (in `requirements.txt`)

```bash
# (recommended) create a venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r GameOfLife_JA/requirements.txt   # installs pytest
```

---

## 3) Quick start

From the **repository root**:

```bash
python GameOfLife_JA/ja_main.py 20 40 \
  -p GameOfLife_JA/patterns/glider.txt \
  -n 50 --log sim.log --snapshot-every 5 --outdir snapshots
```

You’ll get:

- Final board printed to the terminal (ASCII, `■` = live, `·` = dead)
- `sim.log` — generations 0…50 as ASCII boards
- `snapshots/` — `gen_00000.txt`, `gen_00005.txt`, … with live-cell coordinates

---

## 4) CLI options

| Option | Default | Meaning |
|---|---|---|
| `rows cols` | — | Grid size (required) |
| `-p, --pattern PATH` | — | Pattern file to load (see §5) |
| `-r, --rule {conway,highlife,...}` | `conway` | Evolution rule (plugins supported) |
| `-n, --steps N` | `10` | Number of generations to simulate |
| `--wrap` | `False` | Enable toroidal boundaries |
| `--log FILE` | — | Write “Generation N + board” to `FILE` |
| `--snapshot-every N` | `0` | Save coordinate snapshots every `N` steps |
| `--outdir DIR` | `snapshots` | Snapshot directory |

Examples:

```bash
# HighLife rule
python GameOfLife_JA/ja_main.py 20 40 -p GameOfLife_JA/patterns/glider.txt -n 50 -r highlife

# Toroidal wrap (edges connect)
python GameOfLife_JA/ja_main.py 20 40 -p GameOfLife_JA/patterns/glider.txt -n 50 --wrap
```

> Note: In **non-wrap** mode, `JABoard.ja_step()` dispatches to the rule registry (`ja_rules`).  
> In **wrap** mode, neighbor counts use modulo indexing inside `JABoard`.

---

## 5) Pattern file format (regex-parsed)

A pattern is a small text file listing **which cells start alive**:

```text
# Comments allowed
title: Glider
size: 20x40     # optional; if present, must match CLI size

# Coordinates: zero-based (row,col)
1,2
2,3
3,1
3,2
3,3
```

- `title:` → stored on the board and in snapshots  
- `size: ROWSxCOLS` → enforced if present (mismatch triggers a clear error)  
- Coordinates accept `R,C` **or** `R C`  
- Blank lines and `#` comments are ignored

---

## 6) Snapshots & logs

**Log file** (`--log`) writes:

```
Generation N
<ASCII board>
```

**Snapshots** (`--snapshot-every N`) write compact, reproducible files:

```text
title: Glider
size: 20x40
# generation: 15
2,1
2,2
2,3
```

You can reload a snapshot as a pattern.

---

## 7) Testing (optional)

```bash
pytest -q GameOfLife_JA/ja_test_project.py
```

Covers:
- Pattern loading (file I/O + regex)
- Rule evolution correctness (blinker)
- Board initialization invariants

---

## 8) Design notes

- **`JABoard`**: owns grid state, loads patterns, saves snapshots, `ja_step()`  
  - non-wrap → dispatches to `ja_rules.ja_evolve_grid`  
  - wrap → toroidal neighbors handled internally
- **`ja_rules`**: rule **registry**. Add rules via `@ja_register_rule("name")`.
- **`ja_meta`**: attaches helpers (e.g., `ja_pretty_print`) to `JABoard` at import time.
- **`ja_errors`**: custom exceptions with friendly messages.

---

## 9) Troubleshooting

- **“Pattern declares size … which does not match …”**  
  The `size:` header must match CLI `rows cols`.

- **“Invalid pattern line”**  
  A line didn’t match `title:`, `size:`, or a coordinate (check for typos).

- **Out-of-bounds coordinate (non-wrap)**  
  Coordinates must be within `0..rows-1` and `0..cols-1`. Use `--wrap` to allow toroidal wrap.

---

## 10) Reproduce the report artifacts

```bash
python GameOfLife_JA/ja_main.py 20 40 \
  -p GameOfLife_JA/patterns/glider.txt \
  -n 50 --log sim.log --snapshot-every 5 --outdir snapshots

# Optional: run tests
pytest -q GameOfLife_JA/ja_test_project.py
```

Artifacts:
- `sim.log`
- `snapshots/` (`gen_00000.txt`, `gen_00005.txt`, …)

---

## License / Attribution

Developed for ACIT4420 (Problem Solving with Python) — Part II: Game of Life.  
You may reuse or extend it for educational purposes with attribution.
Jawdat Andraous
