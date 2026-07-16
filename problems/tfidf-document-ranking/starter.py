
def rank(docs, query):
    # TODO: tokenize (lowercase, split on non-alphanumeric), smoothed idf from
    # docs only, l2-normalized tf-idf vectors, cosine scores, deterministic sort.
    n = len(docs)
    return {"ranking": list(range(n)), "scores": [0.0] * n}

def solve(payload):
    data = payload
    return rank(data["docs"], data["query"])
