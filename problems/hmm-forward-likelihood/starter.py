
def forward(start, trans, emit, obs):
    # TODO: log-space forward recursion with logsumexp (NOT max).
    return 0.0

def solve(payload):
    data = payload
    return forward(data["start"], data["trans"], data["emit"], data["obs"])
