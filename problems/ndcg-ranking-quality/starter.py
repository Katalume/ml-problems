
def ndcg(relevances, k):
    # TODO: exponential-gain DCG with log2(i+1) discount, positions from 1.
    return {"dcg": 0.0, "idcg": 0.0, "ndcg": 0.0}

def solve(payload):
    data = payload
    return ndcg(data["relevances"], data["k"])
