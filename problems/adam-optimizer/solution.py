import math

def solve(payload):
    data = payload
    x = data["x0"]; m = v = 0.0
    b1, b2, eps = 0.9, 0.999, 1e-8
    for t in range(1, data["steps"]+1):
        g = data["a"]*x + data["b"]
        m = b1*m + (1-b1)*g
        v = b2*v + (1-b2)*g*g
        mh = m/(1-b1**t); vh = v/(1-b2**t)
        x -= data["lr"]*mh/(math.sqrt(vh)+eps)
    return {"x": round(x,6), "m": round(m,6), "v": round(v,6)}
