import math

def solve(payload):
    data = payload
    X = data["X"]; n = len(X); d = len(X[0])
    means = [sum(r[j] for r in X)/n for j in range(d)]
    Xc = [[r[j]-means[j] for j in range(d)] for r in X]
    C = [[sum(Xc[i][a]*Xc[i][b] for i in range(n))/n for b in range(d)] for a in range(d)]
    def top(Cm):
        v = [1.0/math.sqrt(d)]*d
        for _ in range(300):
            w = [sum(Cm[a][b]*v[b] for b in range(d)) for a in range(d)]
            norm = math.sqrt(sum(x*x for x in w))
            if norm == 0: break
            v = [x/norm for x in w]
        lam = sum(v[a]*sum(Cm[a][b]*v[b] for b in range(d)) for a in range(d))
        piv = max(range(d), key=lambda k: (abs(v[k]), -k))
        if v[piv] < 0: v = [-x for x in v]
        return v, lam
    v1, l1 = top(C)
    C2 = [[C[a][b] - l1*v1[a]*v1[b] for b in range(d)] for a in range(d)]
    v2, l2 = top(C2)
    proj = [[round(sum(Xc[i][j]*v1[j] for j in range(d)),4),
             round(sum(Xc[i][j]*v2[j] for j in range(d)),4)] for i in range(n)]
    return {"pc1": [round(x,4) for x in v1], "pc2": [round(x,4) for x in v2],
            "eig1": round(l1,4), "eig2": round(l2,4), "projection": proj}
