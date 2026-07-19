import math

def solve(payload):
    data = payload
    losses = []
    for t, row in zip(data["y_true"], data["probs"]):
        p = min(max(row[t], 1e-15), 1-1e-15)
        losses.append(-math.log(p))
    worst = 0
    for i2 in range(1, len(losses)):
        if losses[i2] > losses[worst]: worst = i2
    return {"loss": round(sum(losses)/len(losses), 4), "worst": worst}
