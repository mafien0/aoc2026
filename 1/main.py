# It doesn't work i fucked up original version
DATA_FILE = "input.txt"
OFTEN_LEN = 3

biggest = 0
n_count = {}


def prepend(l, n, i):
    for k in range(len(l) - 1, i, -1):
        l[k] = l[k - 1]
    l[i] = n


def safe_get(l, i, n):
    try:
        return l[i]
    except IndexError:
        return n


def mult(l):
    n = safe_get(l, 0, 1)
    for i in range(1, len(l)):
        print(n, l[i])
        n *= i
    return n


with open(DATA_FILE, "r") as file:
    for line in file:
        n = int(line.strip())
        count = n_count.get(n, 0)
        n_count[n] = count + 1
        biggest = max(biggest, n)


def first():
    often_n = [0 for _ in range(OFTEN_LEN)]
    for n, c in n_count.items():
        for i in range(len(often_n)):
            if c > n_count.get(often_n[i], 0):
                prepend(often_n, n, i)
                break
    return mult(often_n)


def second():
    rare_n = [biggest for _ in range(OFTEN_LEN)]
    for n, c in n_count.items():
        for i in range(len(rare_n)):
            if c < n_count.get(rare_n[i], biggest):
                prepend(rare_n, n, i)
                break
    return mult(rare_n)

print(f"First: {first()}")
print(f"Second: {second()}")
