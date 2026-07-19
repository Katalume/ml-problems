
def solve(payload):
    data = payload
    x, y, deg = data["x"], data["y"], data["degree"]
    m = deg + 1
    V = [[xi**j for j in range(m)] for xi in x]
    A = [[sum(V[i][a]*V[i][b] for i in range(len(x))) + (1e-9 if a==b else 0.0)
          for b in range(m)] for a in range(m)]
    rhs = [sum(V[i][a]*y[i] for i in range(len(x))) for a in range(m)]
    Mx = [row[:] + [rhs[r]] for r, row in enumerate(A)]
    for col in range(m):
        piv = max(range(col, m), key=lambda r: abs(Mx[r][col]))
        Mx[col], Mx[piv] = Mx[piv], Mx[col]
        p = Mx[col][col]
        for r in range(col+1, m):
            f = Mx[r][col]/p
            for cc in range(col, m+1): Mx[r][cc] -= f*Mx[col][cc]
    c = [0.0]*m
    for r in range(m-1, -1, -1):
        c[r] = (Mx[r][m] - sum(Mx[r][k]*c[k] for k in range(r+1, m)))/Mx[r][r]
    return [round(v, 4) for v in c]
