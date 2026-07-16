import json
import sys

def f1_score(y_true, y_pred):
    # TODO: count TP/FP/FN, compute precision and recall with zero-guards,
    # return the harmonic mean rounded to 4 decimals.
    return 0.0

data = json.loads(sys.stdin.read())
print(json.dumps(f1_score(data["y_true"], data["y_pred"])))
