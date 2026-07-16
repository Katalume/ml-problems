
def multiclass_f1(y_true, y_pred, k):
    tp = [0] * k
    fp = [0] * k
    fn = [0] * k
    for t, p in zip(y_true, y_pred):
        if t == p:
            tp[t] += 1
        else:
            fp[p] += 1
            fn[t] += 1
    per_class = []
    for c in range(k):
        denom = 2 * tp[c] + fp[c] + fn[c]
        per_class.append(2 * tp[c] / denom if denom else 0.0)
    micro_denom = 2 * sum(tp) + sum(fp) + sum(fn)
    return {
        "macro": round(sum(per_class) / k, 4),
        "micro": round(2 * sum(tp) / micro_denom if micro_denom else 0.0, 4),
        "per_class": [round(v, 4) for v in per_class],
    }

def solve(payload):
    data = payload
    return multiclass_f1(data["y_true"], data["y_pred"], data["num_classes"])
