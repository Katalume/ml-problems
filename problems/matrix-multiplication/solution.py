
def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = [[0.0] * p for _ in range(n)]
    for i in range(n):
        for k in range(m):
            a = A[i][k]
            for j in range(p):
                C[i][j] += a * B[k][j]
    return [[round(v, 4) for v in row] for row in C]

def solve(payload):
    data = payload
    return matmul(data["A"], data["B"])
