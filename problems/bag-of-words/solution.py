import re
from collections import Counter

TOKEN = re.compile(r"[a-z0-9]+")

def bow(docs):
    token_lists = [TOKEN.findall(d.lower()) for d in docs]
    vocab = sorted({t for toks in token_lists for t in toks})
    index = {t: i for i, t in enumerate(vocab)}
    counts = []
    for toks in token_lists:
        row = [0] * len(vocab)
        for t, c in Counter(toks).items():
            row[index[t]] = c
        counts.append(row)
    return {"vocabulary": vocab, "counts": counts}

def solve(payload):
    data = payload
    return bow(data["docs"])
