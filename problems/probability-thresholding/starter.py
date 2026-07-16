
def binarize(probs, threshold):
    # TODO: p >= threshold -> 1 else 0; count the ones.
    return {"labels": [], "positives": 0}

def solve(payload):
    data = payload
    return binarize(data["probs"], data["threshold"])
