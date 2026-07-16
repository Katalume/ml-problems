
def accuracy(y_true, y_pred):
    hits = sum(1 for t, p in zip(y_true, y_pred) if t == p)
    return round(hits / len(y_true), 4)

def solve(payload):
    data = payload
    return accuracy(data["y_true"], data["y_pred"])
