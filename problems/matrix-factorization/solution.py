import math
import random

def solve(payload):
    data = payload
    R = data["R"]; nu = len(R); ni = len(R[0]); rk = data["rank"]
    rng = random.Random(data["seed"])
    U = [[rng.uniform(-0.1,0.1) for _ in range(rk)] for _ in range(nu)]
    V = [[rng.uniform(-0.1,0.1) for _ in range(rk)] for _ in range(ni)]
    lr, reg = data["lr"], data["reg"]
    for _ in range(data["epochs"]):
        for u in range(nu):
            for it in range(ni):
                if R[u][it] is None: continue
                err = R[u][it] - sum(U[u][f]*V[it][f] for f in range(rk))
                for f in range(rk):
                    uu, vv = U[u][f], V[it][f]
                    U[u][f] = uu + lr*(err*vv - reg*uu)
                    V[it][f] = vv + lr*(err*uu - reg*vv)
    se, cnt = 0.0, 0
    pred = [[0.0]*ni for _ in range(nu)]
    for u in range(nu):
        for it in range(ni):
            p = sum(U[u][f]*V[it][f] for f in range(rk))
            pred[u][it] = round(p, 4)
            if R[u][it] is not None:
                se += (R[u][it]-p)**2; cnt += 1
    return {"rmse": round(math.sqrt(se/cnt), 4), "pred": pred}
