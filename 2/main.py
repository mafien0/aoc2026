DATA_FILE = "input.txt"

points = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}


with open(DATA_FILE, "r") as f:
    content = f.read().strip()


def first(content):
    current_point = "r"
    walk_dist = 0
    for i in content:
        diff = points[i] - points[current_point]
        if diff <= 0:
            walk_dist += 6
        walk_dist += diff
        current_point = i
    return walk_dist


def second(content):
    order = list(content)
    current_point = "r"
    for i in range(len(order)):
        # (flag, point, index)
        best_match = ("", 0, 0)
        for k in range(i, len(order)):
            diff = points[order[k]] - points[current_point]
            if diff <= 0:
                diff += 6
            if diff > best_match[1]:
                best_match = (order[k], diff, k)

        if best_match[1] != 0:
            # swap em
            order[i], order[best_match[2]] = order[best_match[2]], order[i]
            current_point = best_match[0]
    return first(order)


print(f"First:  {first(content)}")
print(f"Second: {second(content)}")
