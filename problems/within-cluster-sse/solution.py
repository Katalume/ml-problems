
def solve(payload):
    data = payload
    out = []
    for cents in data["candidates"]:
        sse = 0.0
        for x in data["X"]:
            sse += min(sum((a-b)**2 for a,b in zip(x, c)) for c in cents)
        out.append(round(sse, 4))
    return out
