
def solve(payload):
    data = payload
    tp = sum(1 for t,p in zip(data["y_true"],data["y_pred"]) if t==1 and p==1)
    fp = sum(1 for t,p in zip(data["y_true"],data["y_pred"]) if t==0 and p==1)
    fn = sum(1 for t,p in zip(data["y_true"],data["y_pred"]) if t==1 and p==0)
    P = tp/(tp+fp) if tp+fp else 0.0
    Rc = tp/(tp+fn) if tp+fn else 0.0
    out = []
    for b in data["betas"]:
        den = b*b*P + Rc
        out.append(0.0 if den == 0 else round((1+b*b)*P*Rc/den, 4))
    return out
