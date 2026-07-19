
def solve(payload):
    data = payload
    S = len(data["start"]); obs = data["obs"]; T = len(obs)
    tr, em = data["trans"], data["emit"]
    alpha = [[0.0]*S for _ in range(T)]; scale = [0.0]*T
    for s in range(S): alpha[0][s] = data["start"][s]*em[s][obs[0]]
    scale[0] = sum(alpha[0]); alpha[0] = [v/scale[0] for v in alpha[0]]
    for t in range(1, T):
        for s in range(S):
            alpha[t][s] = em[s][obs[t]]*sum(alpha[t-1][p]*tr[p][s] for p in range(S))
        scale[t] = sum(alpha[t]); alpha[t] = [v/scale[t] for v in alpha[t]]
    beta = [[1.0]*S for _ in range(T)]
    for t in range(T-2, -1, -1):
        for s in range(S):
            beta[t][s] = sum(tr[s][q]*em[q][obs[t+1]]*beta[t+1][q] for q in range(S))/scale[t+1]
    gamma = []
    for t in range(T):
        row = [alpha[t][s]*beta[t][s] for s in range(S)]
        tot = sum(row)
        gamma.append([round(v/tot, 4) for v in row])
    return gamma
