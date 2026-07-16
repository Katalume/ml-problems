
def confusion_matrix(y_true, y_pred, k):
    M = [[0] * k for _ in range(k)]
    for t, p in zip(y_true, y_pred):
        M[t][p] += 1
    return M

def solve(payload):
    data = payload
    return confusion_matrix(data["y_true"], data["y_pred"], data["num_classes"])
