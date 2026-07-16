
def chi2_select(X, y, top_k):
    # TODO: sklearn-style chi2 on presence counts; rank desc, ties -> smaller idx.
    return {"selected": [], "scores": []}

def solve(payload):
    data = payload
    return chi2_select(data["X"], data["y"], data["top_k"])
