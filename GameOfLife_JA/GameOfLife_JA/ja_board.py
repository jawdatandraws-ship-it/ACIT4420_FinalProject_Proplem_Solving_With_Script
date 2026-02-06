import re
from typing import List, Iterable, Tuple, Optional
from ja_errors import JAGridDimensionError, JAPatternParseError
from ja_rules import ja_evolve_grid
from ja_meta import ja_attach_to

JACoord = Tuple[int, int]

_JA_COORD_RE = re.compile(r"^\s*(\d+)\s*(?:,|\s)\s*(\d+)\s*$")
_JA_SIZE_RE  = re.compile(r"^\s*size\s*:\s*(\d+)\s*[xX]\s*(\d+)\s*$")
_JA_TITLE_RE = re.compile(r"^\s*title\s*:\s*(.+?)\s*$")

class JABoard:
    def __init__(self, rows: int, cols: int, wrap: bool=False) -> None:
        if rows <= 0 or cols <= 0:
            raise JAGridDimensionError(f"Invalid grid size {rows}x{cols}; both must be > 0.")
        self.rows = rows
        self.cols = cols
        self.wrap = wrap
        self.generation = 0
        self.grid: List[List[int]] = [[0]*cols for _ in range(rows)]
        self.title: Optional[str] = None

    def in_bounds(self, r: int, c: int) -> bool:
        return 0 <= r < self.rows and 0 <= c < self.cols

    def _wrap_idx(self, r: int, c: int):
        return (r % self.rows, c % self.cols)

    def ja_set_alive(self, r: int, c: int) -> None:
        if self.wrap:
            r, c = self._wrap_idx(r, c)
        if not self.in_bounds(r, c):
            raise JAGridDimensionError(f"Coordinate out of bounds: ({r},{c}) for {self.rows}x{self.cols} grid")
        self.grid[r][c] = 1

    def ja_set_dead(self, r: int, c: int) -> None:
        if self.wrap:
            r, c = self._wrap_idx(r, c)
        if not self.in_bounds(r, c):
            raise JAGridDimensionError(f"Coordinate out of bounds: ({r},{c}) for {self.rows}x{self.cols} grid")
        self.grid[r][c] = 0

    def ja_alive_cells(self) -> Iterable[JACoord]:
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == 1:
                    yield (r, c)

    def ja_step(self, rule: str = "conway") -> None:
        if not self.wrap:
            self.grid = ja_evolve_grid(self.grid, rule=rule)
        else:
            rows, cols = self.rows, self.cols
            new = [[0]*cols for _ in range(rows)]
            for r in range(rows):
                for c in range(cols):
                    n = 0
                    for dr in (-1,0,1):
                        for dc in (-1,0,1):
                            if dr == 0 and dc == 0:
                                continue
                            rr, cc = (r+dr) % rows, (c+dc) % cols
                            n += self.grid[rr][cc]
                    if self.grid[r][c] == 1 and n in (2,3):
                        new[r][c] = 1
                    elif self.grid[r][c] == 0 and n == 3:
                        new[r][c] = 1
                    else:
                        new[r][c] = 0
            self.grid = new
        self.generation += 1

    def ja_load_pattern(self, path: str) -> None:
        try:
            with open(path, "r", encoding="utf-8") as f:
                lines = f.readlines()
        except FileNotFoundError as e:
            raise JAPatternParseError(f"File not found: {path}") from e

        declared_rows = declared_cols = None
        coords: list[JACoord] = []
        for i, raw in enumerate(lines, start=1):
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            msize = _JA_SIZE_RE.match(line)
            if msize:
                declared_rows, declared_cols = int(msize.group(1)), int(msize.group(2))
                continue
            mtitle = _JA_TITLE_RE.match(line)
            if mtitle:
                self.title = mtitle.group(1).strip()
                continue
            mcoord = _JA_COORD_RE.match(line)
            if mcoord:
                r, c = int(mcoord.group(1)), int(mcoord.group(2))
                coords.append((r, c))
                continue
            raise JAPatternParseError(f"Malformed line {i} in {path!r}: {raw.strip()}")

        if declared_rows and declared_cols:
            if declared_rows != self.rows or declared_cols != self.cols:
                raise JAPatternParseError(
                    f"Pattern declares size {declared_rows}x{declared_cols} which does not match current board {self.rows}x{self.cols}"
                )

        for r,c in coords:
            self.ja_set_alive(r, c)

    def ja_save_snapshot(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            if self.title:
                f.write(f"title: {self.title}\n")
            f.write(f"size: {self.rows}x{self.cols}\n")
            f.write(f"# generation: {self.generation}\n")
            for r,c in self.ja_alive_cells():
                f.write(f"{r},{c}\n")


@ja_attach_to(JABoard)
def ja_pretty_print(self) -> str:
    lines = []
    for r in range(self.rows):
        line = ''.join('■' if self.grid[r][c] else '·' for c in range(self.cols))
        lines.append(line)
    return "\n".join(lines)
