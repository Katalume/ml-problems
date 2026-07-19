import math

def solve(payload):
    data = payload
    def sig(z): return 1/(1+math.exp(-z))
    w = list(data["w"]); lr = data["lr"]
    pairs = [(data["pos"], sig(sum(a*b for a,b in zip(w, data["pos"]))) - 1)]
    for c in data["negs"]:
        pairs.append((c, sig(sum(a*b for a,b in zip(w, c)))))
    grad_w = [sum(g*c[j] for c, g in pairs) for j in range(len(w))]
    new_ctx = [[round(c[j] - lr*g*w[j], 6) for j in range(len(w))] for c, g in pairs]
    w = [round(w[j] - lr*grad_w[j], 6) for j in range(len(w))]
    return {"w": w, "pos": new_ctx[0], "negs": new_ctx[1:]}
