import json
import sys

def confusion_matrix(y_true, y_pred, k):
    M = [[0] * k for _ in range(k)]
    for t, p in zip(y_true, y_pred):
        M[t][p] += 1
    return M

data = json.loads(sys.stdin.read())
print(json.dumps(confusion_matrix(data["y_true"], data["y_pred"], data["num_classes"])))
