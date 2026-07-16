import json
import sys

def roc_auc(y_true, scores):
    # TODO: concordant pairs / (n_pos * n_neg), ties count 0.5.
    # O(n log n) via sorting is the intended solution.
    return 0.0

data = json.loads(sys.stdin.read())
print(json.dumps(roc_auc(data["y_true"], data["scores"])))
