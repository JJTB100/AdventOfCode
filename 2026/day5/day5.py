import itertools
import collections

with open("2026/input.in") as f:
    buttons = f.read().strip().split(" ")
    
def doButton(screen, button):
    if button[1] == '*':
        return screen * int(button[2])
    elif button[1] == '/':
        return screen // int(button[2])
    elif button[2:4] == '->':
        str_screen = str(screen)
        str_screen = str_screen.replace(button[1], button[4], -1)
        return int(str_screen)
    elif button[1:4] == "oct":
        return int(oct(screen)[2:])
    elif button[1:5] == "bksp":
        return screen // 10
    else:
        return (screen*10)+int(button[1])
    
visited = {0}
queue = collections.deque([0])

while queue:
    curr = queue.popleft()
    for button in buttons:
        nxt = doButton(curr, button)
        if nxt not in visited and nxt <= 9999:
            visited.add(nxt)
            queue.append(nxt)
            
print(sum(visited))