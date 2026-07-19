
def solve(payload):
    data = payload
    vec = [0]*data["n_buckets"]
    for tok in data["tokens"]:
        h = sum((i+1)*ord(ch) for i, ch in enumerate(tok))
        vec[h % data["n_buckets"]] += 1
    return vec
