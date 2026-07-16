
def entropy(labels):
    # TODO: -sum p*log2(p) over observed classes; round to 4 decimals.
    return 0.0

def solve(payload):
    data = payload
    return entropy(data["labels"])
