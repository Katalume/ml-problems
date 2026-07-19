import math

def solve(payload):
    data = payload
    def pearson(a, b):
        n = len(a); ma = sum(a)/n; mb = sum(b)/n
        cov = sum((p-ma)*(q-mb) for p,q in zip(a,b))
        va = math.sqrt(sum((p-ma)**2 for p in a)); vb = math.sqrt(sum((q-mb)**2 for q in b))
        return cov/(va*vb)
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0]*len(v); i = 0
        while i < len(order):
            j = i
            while j < len(order) and v[order[j]] == v[order[i]]: j += 1
            avg = (i + j + 1)/2
            for k in range(i, j): r[order[k]] = avg
            i = j
        return r
    x, y = data["x"], data["y"]
    return {"pearson": round(pearson(x,y),4), "spearman": round(pearson(ranks(x),ranks(y)),4)}
