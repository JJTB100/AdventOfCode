from collections import Counter
import math

print(math.prod(list(map(int, [k for k, v in Counter(open("2026/input.in").read().splitlines()).most_common(3)]))))
print(math.prod(list(map(int, [k for k, v in Counter(open("2026/input.in").read().splitlines()).most_common()[:-4:-1]]))))
