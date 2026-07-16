import json
import sys
from itertools import groupby

def roc_auc(y_true, scores):
    pairs = sorted(zip(scores, y_true))
    n_pos = sum(y_true)
    n_neg = len(y_true) - n_pos
    seen_neg = 0.0
    total = 0.0
    for _, group in groupby(pairs, key=lambda x: x[0]):
        g = list(group)
        g_pos = sum(1 for _, y in g if y == 1)
        g_neg = len(g) - g_pos
        # positives in this tie group: beat all strictly-lower negatives,
        # half-credit against negatives in the same group
        total += g_pos * (seen_neg + 0.5 * g_neg)
        seen_neg += g_neg
    return round(total / (n_pos * n_neg), 4)

data = json.loads(sys.stdin.read())
print(json.dumps(roc_auc(data["y_true"], data["scores"])))
