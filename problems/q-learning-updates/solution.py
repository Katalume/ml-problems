
def solve(payload):
    data = payload
    Q = [[0.0]*data["n_actions"] for _ in range(data["n_states"])]
    for s, a, r, sn, done in data["transitions"]:
        target = r if done else r + data["gamma"]*max(Q[sn])
        Q[s][a] += data["alpha"]*(target - Q[s][a])
    policy = []
    for row in Q:
        best = 0
        for a in range(1, len(row)):
            if row[a] > row[best]: best = a
        policy.append(best)
    return {"Q": [[round(v,4) for v in row] for row in Q], "policy": policy}
