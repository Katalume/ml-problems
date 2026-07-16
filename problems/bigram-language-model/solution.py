import math
from collections import Counter

def score(corpus, query):
    unigrams = Counter()
    bigrams = Counter()
    vocab = set()
    for sentence in corpus:
        toks = ["<s>"] + sentence.lower().split() + ["</s>"]
        vocab.update(toks)
        unigrams.update(toks)
        bigrams.update(zip(toks, toks[1:]))
    V = len(vocab)
    toks = ["<s>"] + query.lower().split() + ["</s>"]
    lp = 0.0
    for a, b in zip(toks, toks[1:]):
        lp += math.log((bigrams[(a, b)] + 1) / (unigrams[a] + V))
    return round(lp, 4)

def solve(payload):
    data = payload
    return score(data["corpus"], data["query"])
