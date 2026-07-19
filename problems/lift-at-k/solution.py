
def solve(payload):
    data = payload
    y, s, k = data["y_true"], data["scores"], data["k"]
    order = sorted(range(len(y)), key=lambda i: (-s[i], i))
    top = order[:k]
    topk_rate = sum(y[i] for i in top)/k
    base = sum(y)/len(y)
    return round(topk_rate/base, 4)
