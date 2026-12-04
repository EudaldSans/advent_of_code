from typing import Tuple, List
import numpy as np

from collections import namedtuple


Point = namedtuple('Point', ['x', 'y'])


class Square:
    def __init__(self, a: Point, b: Point, c: Point, d: Point):
        self.points = set()
        self.points.add(a)
        self.points.add(b)
        self.points.add(c)
        self.points.add(d)

    def __eq__(self, other: 'Square'):
        for point in other.points:
            if point not in self.points:
                return False

        return True

    def __str__(self):
        return f'\n{self.points}'


def parse_grid(grid_lines: List[str]) -> np.array:
    return np.array(
        [[1 if c == '#' else 0 for c in line] for line in grid_lines],
        dtype=int
    )


def check_straight_squares(sub_grid: np.array) -> int:
    count = 0
    side = 1

    w = np.size(sub_grid, 0)
    h = np.size(sub_grid, 1)

    while side < w and side < h:
        if sub_grid[0, side] and sub_grid[side, 0] and sub_grid[side, side]:
            count += 1

        side += 1

    return count


def paint_square(width: int, height: int, square: Square) -> None:
    grid = np.zeros((width, height))

    for point in square.points:
        grid[point.x, point.y] = 1

    grid = np.array(
        [['#' if c else '·' for c in line] for line in grid],
        dtype=str
    )

    print(grid)


def check_rotated_squares(grid: np.array) -> int:
    count = 0

    candidates = list(zip(*np.nonzero(grid)))
    candidates = [Point(int(x), int(y)) for x, y in candidates]

    w = np.size(grid, 0)
    h = np.size(grid, 1)

    checked_squares = list()

    for a in candidates:
        for b in candidates:
            if a == b:
                continue

            dist = Point(b.x - a.x, b.y - a.y)

            c = Point(b.x - dist.y, b.y + dist.x)
            d = Point(a.x - dist.y, a.y + dist.x)

            if c.x < 0 or c.x >= w or c.y < 0 or c.y >= h:
                continue

            if d.x < 0 or d.x >= w or d.y < 0 or d.y >= h:
                continue

            if grid[c.x, c.y] and grid[d.x, d.y]:
                square_candidate = Square(a, b, c, d)
                if square_candidate not in checked_squares:
                    count += 1
                    checked_squares.append(square_candidate)

    return count


def main(filename: str):
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines()]

    straight_squares = 0
    grid = parse_grid(lines)

    for x, line in enumerate(grid):
        for y, position in enumerate(line):
            if position == 0:
                continue

            straight_squares += check_straight_squares(grid[x:, y:])

    print(f'{straight_squares=}')

    rotated_squares = check_rotated_squares(grid)

    print(f'{rotated_squares=}')


if __name__ == '__main__':
    main('example_1.txt')
    main('example_2.txt')
    main('example_3.txt')
    main('example_4.txt')

    main('map.txt')
