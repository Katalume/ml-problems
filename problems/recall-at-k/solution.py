
def solve(payload):
    data = payload
    per = []
    for ranked, rel in zip(data["rankings"], data["relevant"]):
        rs = set(rel)
        if not rs:
            per.append(0.0); continue
        hit = sum(1 for x in ranked[:data["k"]] if x in rs)
        per.append(round(hit/len(rs), 4))
    mean = round(sum(per)/len(per), 4)
    return {"per_user": per, "mean": mean}
