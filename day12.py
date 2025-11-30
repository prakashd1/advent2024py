def prepare_input():
    with open('./data/day12.txt') as f:
        lines = f.read().splitlines()
    grid = []
    for line in lines:
        grid.append([c for c in line])
    return grid


dir = [[1, 0], [-1, 0], [0, 1], [0, -1]]


def part1():
    seen = set()
    total = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            moves = [(x, y)]
            plants, perimeter = 0, 0
            if (x, y) in seen:
                continue

            while len(moves) != 0:
                curr = moves.pop()
                if (curr[0], curr[1]) in seen:
                    continue
                seen.add((curr[0], curr[1]))
                plants += 1

                for d in dir:
                    nx = curr[0] + d[0]
                    ny = curr[1] + d[1]

                    if not (0 <= nx < len(grid) and 0 <= ny < len(grid[0])):
                        perimeter += 1
                    elif grid[nx][ny] != grid[x][y]:
                        perimeter += 1

                    if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == grid[curr[0]][curr[1]] and (
                            nx, ny) not in seen:
                        moves.append((nx, ny))

            # once this is done we can calculate total cost
            # print(f"{grid[x][y]} : {plants} * {perimeter}".format())
            total += plants * perimeter

    print(total)


# This is very tough part tbh
def part2():
    M = grid
    c = 0
    V = set()
    D = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for i in range(len(M)):
        for j in range(len(M[0])):
            if (i, j) in V:
                continue
            l = M[i][j]
            q = [(i, j)]
            s = set()
            while q:
                (ii, jj) = q.pop()
                if (ii, jj) in s:
                    continue
                s.add((ii, jj))
                for d in D:
                    x, y = ii + d[0], jj + d[1]
                    if x in range(len(M)) and y in range(len(M[x])) and M[x][y] == l:
                        q.append((x, y))
            A = len(s)
            sides = set()
            for p in s:
                for d in D:
                    pp = p
                    if (p[0] + d[0], p[1] + d[1]) not in s:
                        while pp in s and (pp[0] + d[0], pp[1] + d[1]) not in s:
                            pp = pp[0] - d[1], pp[1] + d[0]
                        sides.add((pp, d))
            c += A * (len(sides))
            V.update(s)
    print(c)


def is_target(r, c, target):
    if 0 <= r < len(grid) and 0 <= c <= len(grid[0]):
        return grid[r][c] == target
    return False




grid = prepare_input()
part1()

part2()
