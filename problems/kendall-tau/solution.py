
def solve(payload):
    data = payload
    x, y = data["x"], data["y"]; n = len(x)
    c = d = 0
    for i in range(n):
        for j in range(i+1, n):
            s = (x[i]-x[j])*(y[i]-y[j])
            if s > 0: c += 1
            elif s < 0: d += 1
    return round((c-d)/(n*(n-1)/2), 4)
