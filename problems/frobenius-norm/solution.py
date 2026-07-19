import math

def solve(payload):
    data = payload
    A, B = data["A"], data["B"]
    def f(M): return math.sqrt(sum(v*v for row in M for v in row))
    D = [[a-b for a,b in zip(ra,rb)] for ra,rb in zip(A,B)]
    return {"norm_a": round(f(A),4), "norm_b": round(f(B),4), "distance": round(f(D),4)}
