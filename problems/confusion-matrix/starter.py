import json
import sys

def confusion_matrix(y_true, y_pred, k):
    # TODO: M[i][j] counts samples with true class i predicted as j.
    return [[0] * k for _ in range(k)]

data = json.loads(sys.stdin.read())
print(json.dumps(confusion_matrix(data["y_true"], data["y_pred"], data["num_classes"])))
