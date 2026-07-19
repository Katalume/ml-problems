import math

def solve(payload):
    data = payload
    Q, K, V = data["Q"], data["K"], data["V"]
    dk = len(K[0])
    W = []
    for q in Q:
        scores = [sum(a*b for a,b in zip(q, k))/math.sqrt(dk) for k in K]
        m = max(scores); e = [math.exp(s-m) for s in scores]; ssum = sum(e)
        W.append([v/ssum for v in e])
    out = [[sum(w[i]*V[i][j] for i in range(len(V))) for j in range(len(V[0]))] for w in W]
    return {"weights": [[round(v,4) for v in r] for r in W],
            "output": [[round(v,4) for v in r] for r in out]}
