import numpy as np
from typing import List, Dict
from collections import defaultdict

from math import sqrt


def find_neighbors(instructions: Dict[int, List[int]]) -> Dict[int, List[int]]:
    result = defaultdict(list)

    for current, neighbours in instructions.items():
        result[current].extend(neighbours)

        for neighbour in neighbours:
            result[neighbour].append(current)

    return result


def set_up_edge(grid, instructions: Dict[int, List[int]], corner: int, start_x: int, start_y: int, move_vector, edges, corners):
    delta_x, delta_y = move_vector
    x = start_x
    y = start_y

    corner_neighbours = instructions[corner]
    grid[x][y] = corner
    placed_lights = set()
    placed_lights.add(corner)

    current_light = corner_neighbours[0] if corner_neighbours[0] not in grid else corner_neighbours[1]
    x = start_x + delta_x
    y = start_y + delta_y

    while True:
        light_neighbours = instructions[current_light]
        for neighbour in light_neighbours:
            if (neighbour in edges or neighbour in corners) and neighbour not in placed_lights:
                grid[x][y] = current_light
                placed_lights.add(current_light)
                current_light = neighbour
                x = x + delta_x
                y = y + delta_y
                break

        if current_light not in edges:
            break

    next_corner = current_light
    grid[x][y] = next_corner

    return grid, next_corner


def main(input_file: str) -> None:
    with open(input_file) as f:
        instructions = [line.rstrip() for line in f.readlines()]

    instruction_dict = dict()
    for instruction in instructions:
        parts = instruction.split('-')

        source = int(parts[0])
        neighbours = [int(neighbour) for neighbour in parts[1].split(',')]

        instruction_dict[source] = neighbours

    full_map = find_neighbors(instruction_dict)

    corners = list()
    edges = list()
    inner = list()

    for light, neighbours in full_map.items():
        if len(neighbours) == 2:
            corners.append(light)

    for light, neighbours in full_map.items():
        if len(neighbours) == 3:
            edges.append(light)

    for light, neighbours in full_map.items():
        if light not in corners and light not in edges:
            inner.append(light)

    if len(corners) != 4:
        raise ValueError(f'There are not four corners: {corners}')

    if len(corners) + len(edges) + len(inner) != len(full_map):
        raise ValueError(f'Size of map does not match: {corners}, {edges}, {inner}')

    side = sqrt(len(full_map))
    if side != int(side):
        raise ValueError(f'Side is not integer: {side}')

    side = int(side)
    grid = np.zeros((side, side))

    grid, next_corner = set_up_edge(grid, full_map, corners[0], 0, 0, (1, 0), edges, corners)
    grid, next_corner = set_up_edge(grid, full_map, next_corner, side - 1, 0, (0, 1), edges, corners)
    grid, next_corner = set_up_edge(grid, full_map, next_corner, side - 1, side - 1, (-1, 0), edges, corners)
    grid, next_corner = set_up_edge(grid, full_map, next_corner, 0, side - 1, (0, -1), edges, corners)

    print(grid)

    for x in range(1, side - 1):
        for y in range(1, side - 1):
            top_neighbour = grid[x][y-1]
            left_neighbour = grid[x-1][y]

            from_top = full_map[top_neighbour]
            from_left = full_map[left_neighbour]

            matches = [x for x in from_top if x in from_left]

            grid[x][y] = matches[0] if matches[0] not in grid else matches[1]

    print(grid.shape)
    print(f'The middle value is {grid[side//2][side//2]}')

    pos_1 = (47,30)
    pos_2 = (29,59)
    pos_3 = (56,35)

    solved = False
    while not solved:
        offset_x = pos_1[0] - np.where(grid == 1)[0]
        offset_y = pos_1[1] - np.where(grid == 1)[1]

        if offset_x != pos_2[0] - np.where(grid == 2)[0] or offset_y != pos_2[1] - np.where(grid == 2)[1]:
            grid = np.rot90(grid, 1)
            continue

        if offset_x != pos_3[0] - np.where(grid == 3)[0] or offset_y != pos_3[1] - np.where(grid == 3)[1]:
            grid = np.rot90(grid, 1)
            continue

        offset_x = offset_x[0]
        offset_y = offset_y[0]

        if grid[pos_1[0] - offset_x][pos_1[1] - offset_y] != 1:
            raise ValueError(f'1 not found in {pos_1}')
        if grid[pos_2[0] - offset_x][pos_2[1] - offset_y] != 2:
            raise ValueError(f'1 not found in {pos_2}')
        if grid[pos_3[0] - offset_x][pos_3[1] - offset_y] != 3:
            raise ValueError(f'1 not found in {pos_3}')

        coords = np.where(grid == 2026)
        coords = (coords[0][0], coords[1][0])
        coords = (int(coords[0] + offset_x), int(coords[1] + offset_y))

        print(f'The final coordinates of 2026 are {coords[0]},{coords[1]}')

        break


if __name__ == '__main__':
    main('instruction_manual.txt')
