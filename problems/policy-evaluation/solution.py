
def solve(payload):
    data = payload
    S = len(data["policy"])
    V = [0.0]*S
    for _ in range(data["sweeps"]):
        Vn = [0.0]*S
        for s in range(S):
            a = data["policy"][s]
            Vn[s] = data["R"][s][a] + data["gamma"]*sum(data["P"][s][a][t]*V[t] for t in range(S))
        V = Vn
    return [round(v,4) for v in V]
