import functools

content = "965842 9159 3372473 311 0 6 86213 48"

puzzle_input = list(map(int, content.split(" ")))
print(puzzle_input)

cache = {}


@functools.lru_cache(maxsize=None)
def blink(stone, c):
    if c == 0:
        return 1
    if stone == 0:
        return blink(1, c - 1)

    digits = len(str(stone))

    if digits % 2 == 0:
        left = int(str(stone)[:digits // 2])
        right = int(str(stone)[digits // 2:])
        return blink(left, c - 1) + blink(right, c - 1)

    return blink(stone * 2024, c - 1)


def part1():
    total = 0

    for x in puzzle_input:
        if x not in cache:
            y = blink(x, 75)
            cache[x] = y
        total += cache[x]

    return total


result1 = part1()
print(result1)
