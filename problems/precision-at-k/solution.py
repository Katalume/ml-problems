
def precision_at_k(rankings, relevant, k):
    per_user = []
    for ranked, rel in zip(rankings, relevant):
        hits = sum(1 for item in ranked[:k] if item in set(rel))
        per_user.append(round(hits / k, 4))
    mean = round(sum(per_user) / len(per_user), 4)
    return {"per_user": per_user, "mean": mean}

def solve(payload):
    data = payload
    return precision_at_k(data["rankings"], data["relevant"], data["k"])
