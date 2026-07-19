
def solve(payload):
    data = payload
    A = data["A"]; m, n = len(A), len(A[0])
    T = [[A[i][j] for i in range(m)] for j in range(n)]
    tr = round(float(sum(A[i][i] for i in range(m))), 4) if m == n else None
    return {"transpose": T, "trace": tr}
