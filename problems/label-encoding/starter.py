
def label_encode(values):
    # TODO: classes = sorted unique values; encode by index.
    return {"classes": [], "encoded": []}

def solve(payload):
    data = payload
    return label_encode(data["values"])
