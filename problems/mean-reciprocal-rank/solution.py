
def solve(payload):
    data = payload
    total = 0.0
    for ranked, rel in zip(data["rankings"], data["relevant"]):
        rs = set(rel)
        for i, item in enumerate(ranked, start=1):
            if item in rs:
                total += 1.0/i
                break
    return round(total/len(data["rankings"]), 4)
