import math

def solve(payload):
    data = payload
    x, y = data["x"], data["y"]; n = len(x)
    delta, lr = data["delta"], data["lr"]
    w = b = 0.0
    for _ in range(data["epochs"]):
        dw = db = 0.0
        for xi, yi in zip(x, y):
            r = w*xi + b - yi
            g = r if abs(r) <= delta else math.copysign(delta, r)
            dw += g*xi; db += g
        w -= lr*dw/n; b -= lr*db/n
    return {"w": round(w,4), "b": round(b,4)}
