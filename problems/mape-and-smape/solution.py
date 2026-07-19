import math

def solve(payload):
    data = payload
    y, p = data["y_true"], data["y_pred"]; n = len(y)
    mape = sum(abs(a-b)/abs(a) for a,b in zip(y,p))/n*100
    sm = sum((2*abs(a-b)/(abs(a)+abs(b))) if abs(a)+abs(b)>0 else 0.0 for a,b in zip(y,p))/n*100
    return {"mape": round(mape,4), "smape": round(sm,4)}
