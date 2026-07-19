
def solve(payload):
    data = payload
    beams = [([], 0.0)]
    for step in data["logprobs"]:
        cand = []
        for seq, sc in beams:
            for tok, lp in enumerate(step):
                cand.append((seq+[tok], sc+lp))
        cand.sort(key=lambda p: (-p[1], p[0]))
        beams = cand[:data["beam"]]
    best = beams[0]
    return {"tokens": best[0], "score": round(best[1], 4)}
