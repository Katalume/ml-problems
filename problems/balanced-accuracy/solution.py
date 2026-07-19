import math

def solve(payload):
    data = payload
    y, p = data["y_true"], data["y_pred"]
    tp = sum(1 for a,b in zip(y,p) if a==1 and b==1)
    fn = sum(1 for a,b in zip(y,p) if a==1 and b==0)
    tn = sum(1 for a,b in zip(y,p) if a==0 and b==0)
    fp = sum(1 for a,b in zip(y,p) if a==0 and b==1)
    tpr = tp/(tp+fn) if tp+fn else 0.0
    tnr = tn/(tn+fp) if tn+fp else 0.0
    return round((tpr+tnr)/2, 4)
