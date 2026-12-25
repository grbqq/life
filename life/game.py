"""Conway'in Yaşam Oyunu — sıfırdan, bağımlılıksız.

Kurallar (B3/S23):
  * Canlı hücre 2 veya 3 komşusu varsa yaşar.
  * Ölü hücre tam 3 komşusu varsa doğar.
  * Diğer her durumda ölür.
"""

from __future__ import annotations

from dataclasses import dataclass, field

PATTERNS: dict[str, list[str]] = {
    "glider": [".#.", "..#", "###"],
    "blinker": ["###"],
    "toad": [".###", "###."],
    "beacon": ["##..", "##..", "..##", "..##"],
    "block": ["##", "##"],
    "pulsar": [
        "..###...###..",
        ".............",
        "#....#.#....#",
        "#....#.#....#",
        "#....#.#....#",
        "..###...###..",
        ".............",
        "..###...###..",
        "#....#.#....#",
        "#....#.#....#",
        "#....#.#....#",
        ".............",
        "..###...###..",
    ],
}

ALIVE = "█"
DEAD = " "


@dataclass
class Board:
    width: int
    height: int
    cells: set[tuple[int, int]] = field(default_factory=set)
    wrap: bool = True

    def __post_init__(self) -> None:
        if self.width < 1 or self.height < 1:
            raise ValueError("genişlik ve yükseklik en az 1 olmalı")

    # -- sorgu / değiştirme ---------------------------------------------
    def alive(self, x: int, y: int) -> bool:
        return (x, y) in self.cells

    def toggle(self, x: int, y: int) -> None:
        x %= self.width
        y %= self.height
        if (x, y) in self.cells:
            self.cells.discard((x, y))
        else:
            self.cells.add((x, y))

    def place(self, lines: list[str], x0: int = 0, y0: int = 0) -> None:
        for dy, line in enumerate(lines):
            for dx, char in enumerate(line):
                if char in "#Oo*":
                    x, y = x0 + dx, y0 + dy
                    if 0 <= x < self.width and 0 <= y < self.height:
                        self.cells.add((x, y))

    def center_pattern(self, lines: list[str]) -> None:
        height = len(lines)
        width = max((len(line) for line in lines), default=0)
        self.place(lines, (self.width - width) // 2, (self.height - height) // 2)

    # -- simülasyon ------------------------------------------------------
    def step(self) -> "Board":
        counts: dict[tuple[int, int], int] = {}
        for x, y in self.cells:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    nx, ny = x + dx, y + dy
                    if self.wrap:
                        nx %= self.width
                        ny %= self.height
                    elif not (0 <= nx < self.width and 0 <= ny < self.height):
                        continue
                    counts[(nx, ny)] = counts.get((nx, ny), 0) + 1

        next_cells = set()
        for position, count in counts.items():
            if count == 3 or (count == 2 and position in self.cells):
                next_cells.add(position)
        return Board(self.width, self.height, next_cells, self.wrap)

    # -- çıktı -----------------------------------------------------------
    def render(self, color: bool = True) -> list[str]:
        lines: list[str] = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                if self.alive(x, y):
                    row.append("\x1b[32m" + ALIVE + "\x1b[0m" if color else ALIVE)
                else:
                    row.append(DEAD)
            lines.append("".join(row))
        return lines

    def population(self) -> int:
        return len(self.cells)


def make_board(
    pattern: str = "glider",
    width: int = 40,
    height: int = 20,
    wrap: bool = True,
) -> Board:
    if pattern not in PATTERNS:
        raise ValueError(f"bilinmeyen desen: {pattern} (seçenekler: {', '.join(PATTERNS)})")
    board = Board(width, height, wrap=wrap)
    board.center_pattern(PATTERNS[pattern])
    return board
