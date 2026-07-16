import math

def dcg(rels, k):
    return sum((2 ** r - 1) / math.log2(i + 1) for i, r in enumerate(rels[:k], start=1))

def ndcg(relevances, k):
    d = dcg(relevances, k)
    ideal = dcg(sorted(relevances, reverse=True), k)
    return {"dcg": round(d, 4), "idcg": round(ideal, 4), "ndcg": round(d / ideal, 4)}

def solve(payload):
    data = payload
    return ndcg(data["relevances"], data["k"])
