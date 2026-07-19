import math

def solve(payload):
    data = payload
    X, med = data["X"], data["medoids"]
    labels, cost = [], 0.0
    sizes = [0]*len(med)
    for x in X:
        best, bd = 0, None
        for mi, m in enumerate(med):
            dd = math.dist(x, X[m])
            if bd is None or dd < bd:
                best, bd = mi, dd
        labels.append(best); cost += bd; sizes[best] += 1
    return {"labels": labels, "cost": round(cost,4), "sizes": sizes}
