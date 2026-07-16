import json
import sys

def precision_recall(y_true, y_pred):
    # TODO: count TP/FP/FN with one zip pass; guard zero denominators.
    return {"precision": 0.0, "recall": 0.0}

data = json.loads(sys.stdin.read())
print(json.dumps(precision_recall(data["y_true"], data["y_pred"])))
