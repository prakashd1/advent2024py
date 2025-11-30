def prepare_input(file_name):
    with open(file_name, 'r') as file:
        content = file.read().strip()
    g = []
    for line in content.split('\n'):
        g.append(list(map(int, line)))
    return g


grid = prepare_input('./data/day10.txt')

directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]


def part1():
    result = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 0:
                reachable9s = set()
                dfs(grid, i, j, 0, reachable9s)
                print(f"value of {i} and value of {j} is {len(reachable9s)}")
                result += len(reachable9s)
    return result


def dfs(grid, i, j, next, reachable9s):
    if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == -1 or grid[i][j] != next:
        return

    if grid[i][j] == 9:
        reachable9s.add((i, j))
        return
    tmp = grid[i][j]
    grid[i][j] = -1

    for x, y in directions:
        dfs(grid, i + x, j + y, tmp + 1, reachable9s)

    grid[i][j] = tmp


def part2():
    def part2dfs(grid, i, j, next):
        if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == -1 or grid[i][j] != next:
            return 0

        if grid[i][j] == 9:
            return 1
        tmp = grid[i][j]
        grid[i][j] = -1
        res = 0
        for x, y in directions:
            res += part2dfs(grid, i + x, j + y, tmp + 1)

        grid[i][j] = tmp
        return res

    result = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 0:
                result += part2dfs(grid, i, j, 0)
                print(f"value of {i} and value of {j} is {result}")

    return result


result1 = part1()
print(result1)

result2 = part2()
print(result2)
