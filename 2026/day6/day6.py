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
    

def distanceTo(start, end):
    if end not in nodes:
        return -1

    queue = collections.deque([(start, 0)])
    visited = {start}

    while queue:
        current, distance = queue.popleft()
        if current == end:
            return distance

        for neighbor in nodes.get(current, ()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return -1
def distanceToEdge(start):
    if start not in nodes:
        return -1

    queue = collections.deque([(start, 0)])
    visited = {start}

    while queue:
        current, distance = queue.popleft()
        if len(nodes.get(current, ())) == 3:
            return distance

        for neighbor in nodes.get(current, ()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return -1
distances = []
for i in range(3):
    target = i + 1
    dist = distanceTo(2026, target)
    distances.append(dist)
print(f"Distances to 2026: {distances}")
print(f"Distance to 2026-1538: {distanceTo(2026, 1538)}")


distances = []
for i in range(3):
    target = i + 1
    dist = distanceTo(1538, target)
    distances.append(dist)
print(f"Distances to 1538: {distances}")

print(distanceToEdge(2026))
