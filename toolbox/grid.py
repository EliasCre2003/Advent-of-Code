class Grid[T]:
    def __init__(self, data: list[list[T]]):
        w = len(data[0])
        for row in data[1:]:
            if len(row) != w:
                raise ValueError(f"Inconsistent row length in data ({data})")

        self.width = w
        self.height = len(data)
        self._grid = data

    def get(self, x: int, y: int) -> T:
        return self._grid[y][x]

    def set(self, x: int, y: int, val: T):
        self._grid[y][x] = val


def from_string(data: str, split: str = '\n') -> Grid[str]:
    rows = data.split(split)
    return Grid(list(map(list, rows)))

