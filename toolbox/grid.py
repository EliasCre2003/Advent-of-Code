from __future__ import annotations

import copy


class Grid[T]:

    NEIGHBOURS4_COORDS = [
        (0,1), (1, 0), 
        (0, -1), (-1, 0)
    ]

    NEIGHBOURS8_COORDS = [
        (-1,-1), (0, -1), (1, -1),
        (-1, 0),          (1, 0),
        (-1, 1), (0, 1),  (1, 1)
    ]

    def __init__(self, data: list[list[T]]):
        w = len(data[0])
        for row in data[1:]:
            if len(row) != w:
                raise ValueError(f"Inconsistent row length in data ({data})")

        self.width = w
        self.height = len(data)
        self._grid = data

    def _valid_coord(self, x: int, y: int) -> bool:
        return (0 <= x < self.width) and (0 <= y < self.height)

    def get(self, x: int, y: int) -> T | None:
        if self._valid_coord(x, y):
            return self._grid[y][x]
        return None
        # raise ValueError(f"Invalid coordinates ({x}, {y}) for grid of size ({self.width}, {self.height})")

    def set(self, x: int, y: int, val: T):
        if not self._valid_coord(x, y):
            raise ValueError(f"Invalid coordinates ({x}, {y}) for grid of size ({self.width}, {self.height})")
        self._grid[y][x] = val


    def neighbours4(self, x: int, y: int) -> list[T]: 
        neigbours: list[T] = []
        for dx, dy in Grid.NEIGHBOURS4_COORDS:
            try:
                neigbours.append(self.get(x + dx, y + dy))
            except ValueError: pass
        return neigbours


    def neighbours8(self, x: int, y: int) -> list[T]: 
        neigbours: list[T] = []
        for dx, dy in Grid.NEIGHBOURS8_COORDS:
            try:
                neigbours.append(self.get(x + dx, y + dy))
            except ValueError: pass
        return neigbours


    def copy(self) -> Grid[T]:
        return Grid(copy.deepcopy(self._grid))


    def __repr__(self) -> str:
        string = ''
        for y in range(self.height):
            for x in range(self.width):
                string += self.get(x, y)
            string += '\n'
        return string

    def __eq__(self, value):
        if type(value) != type(self): return
        return self._grid == value._grid



def from_string(data: str, split: str = '\n') -> Grid[str]:
    rows = data.split(split)
    return Grid(list(map(list, rows)))