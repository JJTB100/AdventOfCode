with open("2026/input.in", "r") as f:
    data = f.read().splitlines()
    oneline = "".join(data)
    
def tryLength(line):
    for length in range(1, len(line)):
        goodLength = True
        for character in range(length):
            expected = line[character] if line[character] != "?" else None  
            for part in range(len(line) // length + 1):
                if length * part + character >= len(line):
                    break
                #print(line[character], "=?", line[length*part + character])
                if expected is None:
                    expected = line[length*part + character] if line[length*part + character] != "?" else None
                if expected is not None and line[length*part + character] != "?" and expected != line[length*part + character]:
                    goodLength = False
                    
            if not goodLength:
                break
        if goodLength:
            return length
    return len(line)

print(sum(tryLength(line) for line in data))
print(tryLength(oneline))