
def binarize(probs, threshold):
    labels = [1 if p >= threshold else 0 for p in probs]
    return {"labels": labels, "positives": sum(labels)}

def solve(payload):
    data = payload
    return binarize(data["probs"], data["threshold"])
