
def solve(payload):
    data = payload
    x, y = data["x"], data["y"]; n = len(x)
    F = [sum(y)/n]*n
    xs = sorted(set(x))
    for _ in range(data["T"]):
        r = [y[i]-F[i] for i in range(n)]
        best = None
        for a, b in zip(xs, xs[1:]):
            t = (a+b)/2
            li = [i for i in range(n) if x[i] <= t]; ri = [i for i in range(n) if x[i] > t]
            lm = sum(r[i] for i in li)/len(li); rm = sum(r[i] for i in ri)/len(ri)
            sse = sum((r[i]-lm)**2 for i in li) + sum((r[i]-rm)**2 for i in ri)
            if best is None or sse < best[0] - 1e-12:
                best = (sse, t, lm, rm)
        _, t, lm, rm = best
        for i in range(n):
            F[i] += data["lr"]*(lm if x[i] <= t else rm)
    mse = sum((y[i]-F[i])**2 for i in range(n))/n
    return {"preds": [round(v,4) for v in F], "mse": round(mse,4)}
