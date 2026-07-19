import math

def solve(payload):
    data = payload
    outs = []
    for hd in data["heads"]:
        Q, K, V = hd["Q"], hd["K"], hd["V"]
        dk = len(K[0])
        head = []
        for q in Q:
            sc = [sum(a*b for a,b in zip(q,k))/math.sqrt(dk) for k in K]
            mx = max(sc); e = [math.exp(s-mx) for s in sc]; ssum = sum(e)
            w = [v/ssum for v in e]
            head.append([sum(w[i]*V[i][j] for i in range(len(V))) for j in range(len(V[0]))])
        outs.append(head)
    n = len(outs[0])
    concat = [[v for h in outs for v in h[r]] for r in range(n)]
    Wo = data["Wo"]
    res = [[sum(concat[r][k]*Wo[k][j] for k in range(len(Wo))) for j in range(len(Wo[0]))]
           for r in range(n)]
    return [[round(v,4) for v in row] for row in res]
