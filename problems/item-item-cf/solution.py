import math

def solve(payload):
    data = payload
    R = data["R"]; nu = len(R); ni = len(R[0])
    def sim(a, b):
        xs = [(R[u][a], R[u][b]) for u in range(nu) if R[u][a] is not None and R[u][b] is not None]
        if not xs: return 0.0
        dot = sum(p*q for p, q in xs)
        na = math.sqrt(sum(p*p for p, _ in xs)); nb = math.sqrt(sum(q*q for _, q in xs))
        if na == 0 or nb == 0: return 0.0
        return dot/(na*nb)
    S = [[sim(a, b) if a != b else 1.0 for b in range(ni)] for a in range(ni)]
    out = []
    for u, target in data["queries"]:
        cands = [(S[target][j], j) for j in range(ni)
                 if j != target and R[u][j] is not None and S[target][j] > 0]
        cands.sort(key=lambda p: (-p[0], p[1]))
        top = cands[:data["k"]]
        if top:
            num = sum(s*R[u][j] for s, j in top); den = sum(s for s, _ in top)
            out.append(round(num/den, 4)); continue
        col = [R[v][target] for v in range(nu) if R[v][target] is not None]
        if col:
            out.append(round(sum(col)/len(col), 4)); continue
        row = [x for x in R[u] if x is not None]
        out.append(round(sum(row)/len(row), 4) if row else 3.0)
    return out
