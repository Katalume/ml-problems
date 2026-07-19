import collections

def solve(payload):
    data = payload
    from collections import Counter
    c = Counter(data["values"])
    rare = {k for k, n in c.items() if n < data["min_count"]}
    return {"values": ["OTHER" if x in rare else x for x in data["values"]],
            "grouped": sorted(rare)}
