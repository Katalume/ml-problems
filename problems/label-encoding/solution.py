
def label_encode(values):
    classes = sorted(set(values))
    index = {c: i for i, c in enumerate(classes)}
    return {"classes": classes, "encoded": [index[v] for v in values]}

def solve(payload):
    data = payload
    return label_encode(data["values"])
