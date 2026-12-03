def h(s):
    return sum(abs(i//3 - goal.index(t)//3) + abs(i%3 - goal.index(t)%3) for i, t in enumerate(s) if t)

def moves(s):
    b, out = s.index(0), []
    for n in (b-3, b+3, b-1, b+1):
        if 0 <= n < 9 and (b//3 == n//3 or b%3 == n%3):
            t = s.copy(); t[b], t[n] = t[n], t[b]; out.append(t)
    return out

print("Enter Initial State (0 for blank)")
start = [int(x) for _ in range(3) for x in input().split()]
print("Enter Goal State")
goal = [int(x) for _ in range(3) for x in input().split()]
open_, closed = [[start, 0, None]], []
while open_:
    cur = min(open_, key=lambda n: n[1] + h(n[0]))
    open_.remove(cur)
    if cur[0] == goal: break
    closed.append(cur[0])
    for c in moves(cur[0]):
        if c not in closed and all(c != n[0] for n in open_):
            open_.append([c, cur[1] + 1, cur])
else:
    print("No solution found."); exit()
path = []
while cur: path.append(cur[0]); cur = cur[2]
for i, s in enumerate(path[::-1]):
    print("Move", i)
    for r in (0, 3, 6): print(*s[r:r+3])
print("Total moves =", len(path) - 1)
