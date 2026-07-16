
def solve_linear_system(A, b):
    m = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(m):
        pivot = max(range(col, m), key=lambda r: abs(M[r][col]))
        M[col], M[pivot] = M[pivot], M[col]
        p = M[col][col]
        for r in range(col + 1, m):
            f = M[r][col] / p
            for c in range(col, m + 1):
                M[r][c] -= f * M[col][c]
    x = [0.0] * m
    for r in range(m - 1, -1, -1):
        x[r] = (M[r][m] - sum(M[r][c] * x[c] for c in range(r + 1, m))) / M[r][r]
    return x

def ridge(X, y, alpha):
    n = len(X)
    Z = [[1.0] + list(row) for row in X]
    m = len(Z[0])
    A = [[sum(Z[i][a] * Z[i][b] for i in range(n)) + (alpha if a == b else 0.0)
          for b in range(m)] for a in range(m)]
    rhs = [sum(Z[i][a] * y[i] for i in range(n)) for a in range(m)]
    return [round(v, 4) for v in solve_linear_system(A, rhs)]

def solve(payload):
    data = payload
    return ridge(data["X"], data["y"], data["alpha"])
