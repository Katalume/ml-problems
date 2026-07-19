
def solve(payload):
    data = payload
    x, v = data["x0"], 0.0
    for _ in range(data["steps"]):
        g = data["a"]*x + data["b"]
        v = data["beta"]*v - data["lr"]*g
        x = x + v
    loss = 0.5*data["a"]*x*x + data["b"]*x
    return {"x": round(x,6), "v": round(v,6), "loss": round(loss,6)}
