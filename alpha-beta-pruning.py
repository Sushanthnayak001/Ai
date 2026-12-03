from math import inf

def ab(node, alpha, beta, maxp):
    if type(node) == int: return node
    best = -inf if maxp else inf
    for c in node:
        v = ab(c, alpha, beta, not maxp)
        if maxp: best = max(best, v); alpha = max(alpha, best)
        else: best = min(best, v); beta = min(beta, best)
        if alpha >= beta: break
    return best

v = list(map(int, input("Enter Four Leaves : ").split()))
tree = [[v[0], v[1]], [v[2], v[3]]]
print("Best Value:", ab(tree, -inf, inf, True))
