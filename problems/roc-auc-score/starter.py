
def roc_auc(y_true, scores):
    # TODO: concordant pairs / (n_pos * n_neg), ties count 0.5.
    # O(n log n) via sorting is the intended solution.
    return 0.0

def solve(payload):
    data = payload
    return roc_auc(data["y_true"], data["scores"])
