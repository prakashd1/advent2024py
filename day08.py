def solve(filename):
    with open(filename, 'r') as file:
        grid = [line.strip() for line in file.readlines()]

    rows = len(grid)
    cols = len(grid[0])

    antennas = {}
    for r in range(rows):
        for c in range(cols):
            if 'a' <= grid[r][c] <= 'z' or 'A' <= grid[r][c] <= 'Z' or '0' <= grid[r][c] <= '9':
                freq = grid[r][c]
                if freq not in antennas:
                    antennas[freq] = []
                antennas[freq].append((r, c))

    antinodes = set()

    for freq, locations in antennas.items():
        n = len(locations)
        for i in range(n):
            for j in range(i + 1, n):
                r1, c1 = locations[i]
                r2, c2 = locations[j]

                dr = r2 - r1
                dc = c2 - c1

                # Antinode 1: Closer to antenna i
                ar1_num = r1 * 2 + r2
                ac1_num = c1 * 2 + c2

                if ar1_num % 3 == 0 and ac1_num % 3 == 0:
                    ar1 = ar1_num // 3
                    ac1 = ac1_num // 3
                    if 0 <= ar1 < rows and 0 <= ac1 < cols:
                        antinodes.add((ar1, ac1))

                # Antinode 2: Closer to antenna j
                ar2_num = r2 * 2 + r1
                ac2_num = c2 * 2 + c1
                if ar2_num % 3 == 0 and ac2_num % 3 == 0:
                    ar2 = ar2_num // 3
                    ac2 = ac2_num // 3
                    if 0 <= ar2 < rows and 0 <= ac2 < cols:
                        antinodes.add((ar2, ac2))

                # Antinode 3: Further from antenna i
                ar3 = r1 - dr
                ac3 = c1 - dc
                if 0 <= ar3 < rows and 0 <= ac3 < cols:
                    antinodes.add((ar3, ac3))

                # Antinode 4: Further from antenna j
                ar4 = r2 + dr
                ac4 = c2 + dc
                if 0 <= ar4 < rows and 0 <= ac4 < cols:
                    antinodes.add((ar4, ac4))

    print(len(antinodes))


# Call the function with the filename containing the grid
solve("data/day08.txt")
