with open("2026/input.in") as f:
    data = f.read()
    
    
names = ['roygbv'.index(c) for c in data]

# Part 1
print(sum(6-(curr - last) % 6 for last, curr in zip([0]+names, names)))

# Part 2
names = sorted(names)
print(sum(6-(curr - last) % 6 for last, curr in zip([0]+names, names)))
