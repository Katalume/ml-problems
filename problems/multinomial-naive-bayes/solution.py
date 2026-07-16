import math
import re
from collections import Counter, defaultdict

TOKEN = re.compile(r"[a-z0-9]+")

def predict(train_docs, train_labels, test_docs):
    classes = sorted(set(train_labels))
    vocab = set()
    counts = defaultdict(Counter)
    totals = Counter()
    docs_per_class = Counter(train_labels)
    for doc, c in zip(train_docs, train_labels):
        toks = TOKEN.findall(doc.lower())
        vocab.update(toks)
        counts[c].update(toks)
        totals[c] += len(toks)
    V = len(vocab)
    n_docs = len(train_docs)

    preds = []
    for doc in test_docs:
        toks = [t for t in TOKEN.findall(doc.lower()) if t in vocab]
        best_c, best_s = None, -math.inf
        for c in classes:
            s = math.log(docs_per_class[c] / n_docs)
            for t in toks:
                s += math.log((counts[c][t] + 1) / (totals[c] + V))
            if s > best_s:
                best_c, best_s = c, s
        preds.append(best_c)
    return preds

def solve(payload):
    data = payload
    return predict(data["train_docs"], data["train_labels"], data["test_docs"])
