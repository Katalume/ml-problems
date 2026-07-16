
def adaboost(X, y, rounds):
    # TODO: weighted stump search with exact tie rules; alpha with 1e-12
    # guards; multiplicative reweighting + normalization; sign(0) = +1.
    return {"alphas": [], "preds": [1] * len(X)}

def solve(payload):
    data = payload
    return adaboost(data["X"], data["y"], data["rounds"])
