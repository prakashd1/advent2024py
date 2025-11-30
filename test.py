from collections import defaultdict, deque

data = ""
with open('data/day05.txt', 'r') as file:
    data = file.read().strip()


lines = data.split('\n')
b = False
nodes = set()
graph = defaultdict(list, {})
in_degree = defaultdict(int, {})
test = []
q = deque()
ds = set()
for line in lines:
    if line == "":
        b = True
        continue
    if not b:
        parts = line.split('|')
        l = int(parts[0])
        r = int(parts[1])
        nodes.add(l)
        nodes.add(r)
        ds.add(r)


for n in nodes:
    if n not in ds:
        q.append(n)

print(str(q))