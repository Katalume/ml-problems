import math

def solve(payload):
    data = payload
    tp=fp=tn=fn=0
    for t, p in zip(data["y_true"], data["y_pred"]):
        if t==1 and p==1: tp+=1
        elif t==0 and p==1: fp+=1
        elif t==0 and p==0: tn+=1
        else: fn+=1
    denom = (tp+fp)*(tp+fn)*(tn+fp)*(tn+fn)
    return 0.0 if denom == 0 else round((tp*tn - fp*fn)/math.sqrt(denom), 4)
