DATA_FILE = "input.txt"

grid = []
with open(DATA_FILE) as f:
    for line in f:
        grid.append(list(line.strip()))

tree_coords = []
for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            tree_coords.append((y, x))


def find_squares():
    valid_squares = set()
    tree_set = set(tree_coords)

    for i, (y1, x1) in enumerate(tree_coords):
        for y2, x2 in tree_coords[i + 1 :]:
            # Vector A -> B
            dy = y2 - y1
            dx = x2 - x1

            # Rotate vector 90 degrees
            perp_y, perp_x = -dx, dy

            # Try both rotation directions
            for direction in (1, -1):
                py = perp_y * direction
                px = perp_x * direction

                # Calculate remaining corners
                c = (y1 + py, x1 + px)
                d = (y2 + py, x2 + px)

                # Check whether both corners contain trees
                if c in tree_set and d in tree_set:
                    square = tuple(
                        sorted(
                            (
                                (y1, x1),
                                (y2, x2),
                                c,
                                d,
                            )
                        )
                    )
                    valid_squares.add(square)

    return valid_squares


squares = find_squares()
print(len(squares))
