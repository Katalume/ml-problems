import math

def solve(payload):
    data = payload
    y, p = data["y_true"], data["y_pred"]
    tn = sum(1 for a,b in zip(y,p) if a==0 and b==0)
    fp = sum(1 for a,b in zip(y,p) if a==0 and b==1)
    fn = sum(1 for a,b in zip(y,p) if a==1 and b==0)
    return {"specificity": round(tn/(tn+fp),4) if tn+fp else 0.0,
            "npv": round(tn/(tn+fn),4) if tn+fn else 0.0}
