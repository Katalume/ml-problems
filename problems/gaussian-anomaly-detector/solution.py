import math

def solve(payload):
    data = payload
    Xt = data["X_train"]; d = len(Xt[0]); n = len(Xt)
    mu = [sum(r[j] for r in Xt)/n for j in range(d)]
    var = [sum((r[j]-mu[j])**2 for r in Xt)/n for j in range(d)]
    flags, lds = [], []
    log_eps = math.log(data["epsilon"])
    for x in data["X_test"]:
        lp = sum(-0.5*math.log(2*math.pi*var[j]) - (x[j]-mu[j])**2/(2*var[j]) for j in range(d))
        lds.append(round(lp, 4))
        flags.append(1 if lp < log_eps else 0)
    return {"flags": flags, "log_densities": lds}
