from collections import defaultdict, deque


def parse(file_path):
    with open(file_path, "r") as file:
        content = file.read().strip()

    rules_part, updates_part = content.split("\n\n")

    # Parse rules into list of tuples of integers
    rules = []
    for line in rules_part.splitlines():
        x, y = line.split("|")
        rules.append((int(x), int(y)))  # tuple (X, Y) appended to the list

    # Parse updates into lists of integers
    updates = []
    update_lines = updates_part.splitlines()
    for line in update_lines:
        pages = line.split(",")
        updates.append([int(page) for page in pages])

    return rules, updates


def part1(rules, updates):
    total = 0

    for update in updates:
        # Precompute indices for O(1) lookups
        page_indices = {}
        index = 0
        for page in update:
            page_indices[page] = index
            index += 1

        is_valid = True

        for x, y in rules:
            # Instead of checking membership in a list (O(P)),
            # dictionary allows O(1) membership checks.
            if x in page_indices and y in page_indices:  # If both exist in update
                if page_indices[x] > page_indices[y]:  # Rule violated
                    is_valid = False
                    break

        if is_valid:
            middle_page = len(update) // 2  # if even takes from right.
            total += update[middle_page]

    return total


def part2(rules, updates):
    def reorder_update(rules, update):
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        pages_in_update = set(update)

        for x , y in rules:
            if x in pages_in_update and y in pages_in_update:
                graph[x].append(y)
                in_degree[y] += 1
                in_degree[x] += 0

        q = deque()
        for x in in_degree:
            if in_degree[x] == 0:
                q.append(x)

        sorted_order = []
        while q:
            curr = q.popleft()
            sorted_order.append(curr)
            for x in graph[curr]:
                in_degree[x] -= 1
                if in_degree[x] == 0:
                    q.append(x)
        return sorted_order

    total = 0
    for update in updates:

        is_valid = True

        for x , y in rules:
            if x in update and y in update and update.index(x) > update.index(y):
                is_valid = False
                break

        if not is_valid:
            res = reorder_update(rules, update)
            total += res[len(res)//2]
    return total

file_path = "./data/day05.txt"
rules, updates = parse(file_path)
result1 = part1(rules, updates)
print(result1)

result2 = part2(rules, updates)
print(result2)