
def score(corpus, query):
    # TODO: pad with <s> and </s>; Laplace-smoothed bigram log probability.
    return 0.0

def solve(payload):
    data = payload
    return score(data["corpus"], data["query"])
