
def roc_curve(y_true, scores):
    # TODO: sort desc; one point per distinct score AFTER its whole group;
    # start at (0, 0).
    return {"fpr": [0.0], "tpr": [0.0]}

def solve(payload):
    data = payload
    return roc_curve(data["y_true"], data["scores"])
