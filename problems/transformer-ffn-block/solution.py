import math

def solve(payload):
    data = payload
    def matvec(W, v):
        return [sum(v[i]*W[i][j] for i in range(len(v))) for j in range(len(W[0]))]
    out = []
    for x in data["X"]:
        h = [max(0.0, v+b) for v, b in zip(matvec(data["W1"], x), data["b1"])]
        f = [v+b for v, b in zip(matvec(data["W2"], h), data["b2"])]
        r = [a+b for a, b in zip(x, f)]
        d = len(r)
        mu = sum(r)/d
        var = sum((v-mu)**2 for v in r)/d
        out.append([round(data["gamma"][j]*((r[j]-mu)/math.sqrt(var+1e-5))+data["beta"][j], 4)
                    for j in range(d)])
    return out
