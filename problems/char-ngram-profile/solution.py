
def solve(payload):
    data = payload
    s = "".join(ch for ch in data["text"].lower() if ch.isalnum())
    n = data["n"]
    out = {}
    for i in range(len(s)-n+1):
        g = s[i:i+n]; out[g] = out.get(g,0)+1
    return out
