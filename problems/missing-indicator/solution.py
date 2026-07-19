
def solve(payload):
    data = payload
    X = data["X"]
    out = []
    for row in X:
        filled = [0.0 if v is None else v for v in row]
        ind = [1 if v is None else 0 for v in row]
        out.append(filled + ind)
    return out
