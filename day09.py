
puzzle = ""

with open('data/day09.txt', 'r') as file:
    puzzle = file.read()


print(puzzle)
blocks = []
count = 0
blockOrFree = True
for i in range(0, len(puzzle)):
    if blockOrFree:
        for j in range(0, int(puzzle[i])):
            blocks.append(count)
        count += 1
    else:
        for j in range(0, int(puzzle[i])):
            blocks.append('.')
    blockOrFree = not blockOrFree



left = 0
right = len(blocks) -1
while left < right:
    while blocks[left] != '.':
        left += 1
    while not str((blocks[right])).isdigit():
        right -= 1
    while left < len(blocks) and blocks[left] =='.' and str(blocks[right]).isdigit() and right >=0:
        blocks[left], blocks[right] = blocks[right], blocks[left]
        left += 1
        right -= 1

    # print("".join(map(str, blocks)))

count = 0
result = 0
for x in range(0, len(blocks)):
    if str(blocks[x]).isdigit():
        temp = count * int(blocks[x])

        result += temp
        count += 1

print(result)