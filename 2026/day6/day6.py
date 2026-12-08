import collections
import itertools


with open("2026/input.in") as f:
    lines = f.read().strip().split("\n")
    
nodes = {}

for line in lines:
    number, connections = line.split("-")
    connections = set(map(int, connections.split(",")))
    for c in connections:
        if int(number) in nodes:
            nodes[int(number)].add(c)
        else:
            nodes.setdefault(int(number), {c})
        if c in nodes:
            nodes[c].add(int(number))
        else:
            nodes.setdefault(c, {int(number)})
"""
start = []
for n in nodes:
    if len(nodes[n]) <= 2:
        print(f"start: {n}")
        start.append(n)

queue = collections.deque(start)
while queue:
    current = queue.popleft()
    for neighbor in nodes[current]:
        nodes[neighbor].remove(current)
                
        if len(nodes[neighbor]) == 0:
            print(f"end: {neighbor}")
            end = neighbor
            break
        if neighbor in queue:
            continue
        if len(nodes[neighbor]) == 1:
            queue.appendleft(neighbor)
        if len(nodes[neighbor]) == 2:
            queue.append(neighbor)
    nodes[current] = set()
    """
    

def distanceTo2026(end):
    if end not in nodes:
        return -1

    queue = collections.deque([(2026, 0)])
    visited = {2026}

    while queue:
        current, distance = queue.popleft()
        if current == end:
            return distance

        for neighbor in nodes.get(current, ()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return -1

distances = []
for i in range(3):
    target = i + 1
    dist = distanceTo2026(target)
    distances.append(dist)

print(f"Distances: {distances}")

