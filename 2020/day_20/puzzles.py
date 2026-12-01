from collections import defaultdict, deque
import numpy as np
import math
from scipy.ndimage import convolve

from typing import Dict, Tuple, List

TRANSFORMS = [
    lambda x: x,
    lambda x: np.rot90(x, 1),
    lambda x: np.rot90(x, 2),
    lambda x: np.rot90(x, 3),
    lambda x: np.fliplr(x),
    lambda x: np.flipud(x),
    lambda x: np.fliplr(np.rot90(x, 1)),
    lambda x: np.flipud(np.rot90(x, 1))
]


SEA_MONSTER = [
    '                  # ',
    '#    ##    ##    ###',
    ' #  #  #  #  #  #   '
]


def edge_to_int(edge: np.array) -> int:
    return int("".join([str(bit) for bit in edge]))


def get_edges(grid: np.array) -> Dict[str, int]:
    return {
        'top': edge_to_int(grid[0, :]),
        'right': edge_to_int(grid[:, -1]),
        'bottom': edge_to_int(grid[-1, :]),
        'left': edge_to_int(grid[:, 0])
    }


def parse_grid(grid_lines: List[str]) -> np.array:
    return np.array(
        [[1 if c == '#' else 0 for c in line] for line in grid_lines],
        dtype=int
    )


def parse_tile(tile_text: str) -> Tuple[int, np.array, List[int]]:
    lines = tile_text.strip().splitlines()
    header, grid_lines = lines[0], lines[1:]

    tile_id = int(header.removeprefix('Tile').removesuffix(':').strip())

    grid = parse_grid(grid_lines)

    edges = [edge_to_int(transform(grid)[0]) for transform in TRANSFORMS]

    return tile_id, grid, edges


def find_corners(tiles: List[Tuple[int, np.array, List[int]]]) -> List[int]:
    edge_holders = defaultdict(list)
    for tile_id, _, edges in tiles:
        for orient_idx, edge_val in enumerate(edges):
            edge_holders[edge_val].append((tile_id, orient_idx))

    corner_ids = []
    for tile_id, _, edges in tiles:
        neighbours = set()
        for edge_val in edges:
            for other_tile_id, _ in edge_holders[edge_val]:
                if other_tile_id != tile_id:
                    neighbours.add(other_tile_id)

        if len(neighbours) == 2:
            corner_ids.append(tile_id)

    if len(corner_ids) != 4:
        raise ValueError(f"Expected 4 corner tiles, found {len(corner_ids)}: {corner_ids}")

    return corner_ids


def stitch_image(ordered_tiles: List[np.array]) -> np.array:
    stripped_rows = [
        np.hstack([tile[1:-1, 1:-1] for tile in tile_row])
        for tile_row in ordered_tiles
    ]

    return np.vstack(stripped_rows)


def assemble_grid(tiles: List[np.array]) -> List[np.array]:
    num_tiles = len(tiles)
    placed = {(0, 0): tiles[0]}
    unplaced = set(range(1, num_tiles))
    queue = deque([(0, 0)])

    directions = [
        (-1, 0, 'top', 'bottom'),
        (1, 0, 'bottom', 'top'),
        (0, -1, 'left', 'right'),
        (0, 1, 'right', 'left')
    ]

    while queue:
        row, col = queue.popleft()
        current_edges = get_edges(placed[(row, col)])

        for d_row, d_col, my_side, their_side in directions:
            target_pos = (row + d_row, col + d_col)
            if target_pos in placed:
                continue

            needed_edge = current_edges[my_side]

            match_found = False
            for tile_idx in list(unplaced):
                raw_grid = tiles[tile_idx]

                for transform in TRANSFORMS:
                    candidate = transform(raw_grid)
                    if get_edges(candidate)[their_side] == needed_edge:
                        placed[target_pos] = candidate
                        unplaced.remove(tile_idx)
                        queue.append(target_pos)
                        match_found = True
                        break

                if match_found:
                    break

    if unplaced:
        raise ValueError(f'Could not place {len(unplaced)} tiles')

    min_row = min(r for r, _ in placed)
    min_col = min(c for _, c in placed)
    grid_size = math.isqrt(num_tiles)

    ordered_tiles = [
        [placed[(min_row + r, min_col + c)] for c in range(grid_size)]
        for r in range(grid_size)
    ]

    return ordered_tiles


def check_sea_state(image: np.array) -> int:
    sea_state = np.sum(image)

    sea_monster = parse_grid(SEA_MONSTER)
    sea_monster_value = int(np.sum(sea_monster))

    for transform in TRANSFORMS:
        oriented_monster = transform(sea_monster)
        overlap_counts = convolve(image, oriented_monster, mode="constant", cval=0)
        sea_state -= sea_monster_value * int(np.sum(overlap_counts == sea_monster_value))

    return sea_state


def main(file_name: str):
    with open(file_name, 'r') as f:
        tiles = [parse_tile(tile_text) for tile_text in f.read().strip().split('\n\n')]

    corner_ids = find_corners(tiles)
    print(f'The multiplication of the corners is {math.prod(corner_ids)}')

    grids = [grid for _, grid, _ in tiles]

    ordered_tiles = assemble_grid(grids)
    image = stitch_image(ordered_tiles)

    print(f'The sea state is: {check_sea_state(image)}')


if __name__ == '__main__':
    main('satellite_data.txt')
