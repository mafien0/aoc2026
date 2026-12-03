# TODO: part 2
DATA_FILE = "input.txt"

# def safe_get[T](l: list[T], i: int, n: T) -> T:
#     try:
#         return l[i]
#     except IndexError:
#         return n
#

# 2d matrix
map = []
with open(DATA_FILE) as f:
    for line in f:
        map.append(list(line.replace("\n", "")))

# Coordinate system
# y
# 0 #...#
# 1 .....
# 2 .....
# 3 .....
# 4 #...#
#   01234 x


tree_coords = []
for y in range(len(map)):
    for x in range(len(map[y])):
        if map[y][x] == "#":
            tree_coords.append((y, x))


def find_squares():
    valid_squares = []
    for i in tree_coords:
        for k in tree_coords:
            if i[0] == k[0] or i[1] != k[1]:
                continue

            y1 = min(i[0], k[0])
            y2 = max(i[0], k[0])
            d = y2-y1
            x1 = i[1] # x are the same of both
            x2 = i[1]+d

            try:
                if map[y1][x2] != "#":
                    continue
                if map[y2][x2] != "#":
                    continue
            except IndexError:
                continue

            square = ((y1, x1), (y2, x2))
            if square not in valid_squares:
                valid_squares.append(square)
    print(valid_squares)
    return len(valid_squares)


print(find_squares())
# print(tree_coords)
