
def solve(payload):
    data = payload
    total = 0.0
    for ranked, rel in zip(data["rankings"], data["relevant"]):
        rs = set(rel)
        if not rs:
            continue
        hits = 0; ap = 0.0
        for i, item in enumerate(ranked[:data["k"]], start=1):
            if item in rs:
                hits += 1
                ap += hits / i
        total += ap / min(data["k"], len(rs))
    return round(total/len(data["rankings"]), 4)
