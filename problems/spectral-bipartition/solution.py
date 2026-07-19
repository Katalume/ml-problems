import math

def solve(payload):
    data = payload
    A = data["A"]; n = len(A)
    deg = [sum(row) for row in A]
    c = 2*max(deg) + 1
    M = [[(c - deg[i] if i == j else A[i][j]) for j in range(n)] for i in range(n)]
    v = [1.0 if i % 2 == 0 else -1.0 for i in range(n)]
    for _ in range(300):
        w = [sum(M[i][j]*v[j] for j in range(n)) for i in range(n)]
        mu = sum(w)/n
        w = [x - mu for x in w]
        norm = math.sqrt(sum(x*x for x in w))
        if norm == 0: break
        v = [x/norm for x in w]
    labels = [1 if x >= 0 else 0 for x in v]
    cut = sum(1 for i in range(n) for j in range(i+1, n) if A[i][j] and labels[i] != labels[j])
    return {"labels": labels, "cut_edges": cut}
