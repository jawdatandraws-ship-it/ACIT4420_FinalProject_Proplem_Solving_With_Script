
from typing import Callable, Dict, List
from ja_errors import JARuleNotFoundError

JARuleFn = Callable[[List[List[int]]], List[List[int]]]

_JA_RULES: Dict[str, JARuleFn] = {}

def ja_register_rule(name: str):
    """Decorator to register a rule function by name."""
    def deco(fn: JARuleFn) -> JARuleFn:
        _JA_RULES[name.lower()] = fn
        return fn
    return deco

def ja_get_registered_rules():
    return sorted(_JA_RULES.keys())

def ja_evolve_grid(grid: List[List[int]], rule: str = "conway") -> List[List[int]]:
    rule_fn = _JA_RULES.get(rule.lower())
    if not rule_fn:
        raise JARuleNotFoundError(f"Unknown rule '{rule}'. Registered: {ja_get_registered_rules()}")
    return rule_fn(grid)

@ja_register_rule("conway")  # B3/S23
def _ja_conway(grid: List[List[int]]) -> List[List[int]]:
    rows, cols = len(grid), len(grid[0]) if grid else 0
    new = [[0]*cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            n = 0
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    if dr == 0 and dc == 0: 
                        continue
                    rr, cc = r+dr, c+dc
                    if 0 <= rr < rows and 0 <= cc < cols:
                        n += 1 if grid[rr][cc] else 0
            if grid[r][c] == 1 and n in (2,3):
                new[r][c] = 1
            elif grid[r][c] == 0 and n == 3:
                new[r][c] = 1
            else:
                new[r][c] = 0
    return new

@ja_register_rule("highlife")  # B36/S23
def _ja_highlife(grid: List[List[int]]) -> List[List[int]]:
    rows, cols = len(grid), len(grid[0]) if grid else 0
    new = [[0]*cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            n = 0
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    if dr == 0 and dc == 0:
                        continue
                    rr, cc = r+dr, c+dc
                    if 0 <= rr < rows and 0 <= cc < cols:
                        n += 1 if grid[rr][cc] else 0
            if grid[r][c] == 1 and n in (2,3):
                new[r][c] = 1
            elif grid[r][c] == 0 and (n == 3 or n == 6):
                new[r][c] = 1
            else:
                new[r][c] = 0
    return new
