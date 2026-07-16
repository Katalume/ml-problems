
def roc_curve(y_true, scores):
    n_pos = sum(y_true)
    n_neg = len(y_true) - n_pos
    order = sorted(range(len(scores)), key=lambda i: -scores[i])
    fpr, tpr = [0.0], [0.0]
    tp = fp = 0
    i = 0
    while i < len(order):
        j = i
        while j < len(order) and scores[order[j]] == scores[order[i]]:
            if y_true[order[j]] == 1:
                tp += 1
            else:
                fp += 1
            j += 1
        fpr.append(round(fp / n_neg, 4))
        tpr.append(round(tp / n_pos, 4))
        i = j
    return {"fpr": fpr, "tpr": tpr}

def solve(payload):
    data = payload
    return roc_curve(data["y_true"], data["scores"])
