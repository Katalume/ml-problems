
def solve(payload):
    data = payload
    y, ps = data["y_true"], data["probs"]
    return round(sum((p-t)**2 for t, p in zip(y, ps))/len(y), 4)
