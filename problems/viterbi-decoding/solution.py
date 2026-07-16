import json
import math
import sys

def ln(p):
    return math.log(p) if p > 0 else -math.inf

def viterbi(start, trans, emit, obs):
    S, T = len(start), len(obs)
    dp = [[-math.inf] * S for _ in range(T)]
    back = [[0] * S for _ in range(T)]
    for s in range(S):
        dp[0][s] = ln(start[s]) + ln(emit[s][obs[0]])
    for t in range(1, T):
        for s in range(S):
            best_p, best_v = 0, -math.inf
            for p in range(S):
                v = dp[t - 1][p] + ln(trans[p][s])
                if v > best_v:
                    best_p, best_v = p, v
            dp[t][s] = best_v + ln(emit[s][obs[t]])
            back[t][s] = best_p
    last, last_v = 0, -math.inf
    for s in range(S):
        if dp[T - 1][s] > last_v:
            last, last_v = s, dp[T - 1][s]
    path = [last]
    for t in range(T - 1, 0, -1):
        path.append(back[t][path[-1]])
    return path[::-1]

data = json.loads(sys.stdin.read())
print(json.dumps(viterbi(data["start"], data["trans"], data["emit"], data["obs"])))
