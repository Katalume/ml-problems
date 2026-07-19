
def solve(payload):
    data = payload
    A, x = data["A"], data["x"]
    return [round(sum(a*b for a,b in zip(row,x)), 4) for row in A]
