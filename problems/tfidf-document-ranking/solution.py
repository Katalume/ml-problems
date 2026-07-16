import json
import math
import re
import sys
from collections import Counter

TOKEN = re.compile(r"[a-z0-9]+")

def tokenize(text):
    return TOKEN.findall(text.lower())

def l2(vec):
    norm = math.sqrt(sum(v * v for v in vec.values()))
    if norm == 0:
        return {}
    return {t: v / norm for t, v in vec.items()}

def rank(docs, query):
    n = len(docs)
    doc_tokens = [tokenize(d) for d in docs]
    df = Counter()
    for toks in doc_tokens:
        for t in set(toks):
            df[t] += 1
    idf = lambda t: math.log((1 + n) / (1 + df.get(t, 0))) + 1

    doc_vecs = []
    for toks in doc_tokens:
        tf = Counter(toks)
        doc_vecs.append(l2({t: c * idf(t) for t, c in tf.items()}))

    q_tf = Counter(tokenize(query))
    q_vec = l2({t: c * idf(t) for t, c in q_tf.items()})

    scores = []
    for vec in doc_vecs:
        s = sum(w * q_vec.get(t, 0.0) for t, w in vec.items())
        scores.append(s)

    order = sorted(range(n), key=lambda i: (-round(scores[i], 6), i))
    return {"ranking": order, "scores": [round(s, 4) for s in scores]}

data = json.loads(sys.stdin.read())
print(json.dumps(rank(data["docs"], data["query"])))
