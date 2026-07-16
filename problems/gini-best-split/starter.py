
def best_split(values, labels):
    # TODO: candidates are midpoints between consecutive DISTINCT sorted values.
    # Weighted Gini; ties -> smallest threshold. Round outputs to 4 decimals.
    return {"threshold": 0.0, "gini": 1.0}

def solve(payload):
    data = payload
    return best_split(data["values"], data["labels"])
