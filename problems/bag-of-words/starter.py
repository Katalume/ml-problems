
def bow(docs):
    # TODO: lowercase, split on non-alphanumerics, sorted vocab, count rows.
    return {"vocabulary": [], "counts": []}

def solve(payload):
    data = payload
    return bow(data["docs"])
