
def precision_at_k(rankings, relevant, k):
    # TODO: per user |top-k intersect relevant| / k, then the mean.
    return {"per_user": [], "mean": 0.0}

def solve(payload):
    data = payload
    return precision_at_k(data["rankings"], data["relevant"], data["k"])
