import math

def solve(payload):
    data = payload
    y, p = data["y_true"], data["y_pred"]; n = len(y)
    se = sum((a-b)**2 for a,b in zip(y,p))
    sle = sum((math.log1p(a)-math.log1p(b))**2 for a,b in zip(y,p))
    return {"rmse": round(math.sqrt(se/n),4), "rmsle": round(math.sqrt(sle/n),4)}
