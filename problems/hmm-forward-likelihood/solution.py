import math

def ln(p):
    return math.log(p) if p > 0 else -math.inf

def logsumexp(values):
    m = max(values)
    if m == -math.inf:
        return -math.inf
    return m + math.log(sum(math.exp(v - m) for v in values))

def forward(start, trans, emit, obs):
    S = len(start)
    alpha = [ln(start[s]) + ln(emit[s][obs[0]]) for s in range(S)]
    for t in range(1, len(obs)):
        alpha = [
            logsumexp([alpha[p] + ln(trans[p][s]) for p in range(S)]) + ln(emit[s][obs[t]])
            for s in range(S)
        ]
    return round(logsumexp(alpha), 4)

def solve(payload):
    data = payload
    return forward(data["start"], data["trans"], data["emit"], data["obs"])
