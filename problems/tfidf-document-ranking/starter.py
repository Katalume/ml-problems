import json
import sys

def rank(docs, query):
    # TODO: tokenize (lowercase, split on non-alphanumeric), smoothed idf from
    # docs only, l2-normalized tf-idf vectors, cosine scores, deterministic sort.
    n = len(docs)
    return {"ranking": list(range(n)), "scores": [0.0] * n}

data = json.loads(sys.stdin.read())
print(json.dumps(rank(data["docs"], data["query"])))
