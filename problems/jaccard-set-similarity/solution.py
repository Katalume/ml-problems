
def solve(payload):
    data = payload
    A, B = set(data["a"]), set(data["b"])
    u = A | B
    return 1.0 if not u else round(len(A & B)/len(u), 4)
