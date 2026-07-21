import numpy as np


def is_region_valid(region: str, shapes: list[tuple[int, int]]) -> bool:
    """Check if a region is valid based on area heuristic."""
    dimensions_str, requirements_str = region.split(": ")
    width, height = dimensions_str.split("x")

    available_area = int(width) * int(height)
    required_counts = list(map(int, requirements_str.split(" ")))

    required_area = sum(
        count * shape[1] for count, shape in zip(required_counts, shapes)
    )

    return available_area >= required_area


def main():
    with open('regions.txt', 'r') as f:
        lines = ''.join(f.readlines())

    chunks = lines.split('\n\n')

    shape_chunks = chunks[:-1]
    region_chunk = chunks[-1]

    shapes = []
    for chunk in shape_chunks:
        shape_lines = "".join(chunk.split("\n")[1:])
        flattened_shape = shape_lines.replace("\n", "")

        bitmask = int(flattened_shape.translate(str.maketrans("#.", "10")), 2)
        area = flattened_shape.count("#")
        # shape (bitmask for the shape, total occupied area by the shape(number of #))
        shapes.append((bitmask, area))

    valid_region_count = sum(
        is_region_valid(region_line, shapes) for region_line in region_chunk.split("\n")
    )

    print(valid_region_count)


if __name__ == '__main__':
    main()

