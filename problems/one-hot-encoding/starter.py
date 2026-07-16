
def one_hot(values):
    # TODO: columns are the SORTED unique categories.
    return {"categories": [], "encoded": []}

def solve(payload):
    data = payload
    return one_hot(data["values"])
