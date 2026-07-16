
def bin_values(values, k):
    lo, hi = min(values), max(values)
    width = (hi - lo) / k
    edges = [round(lo + i * width, 4) for i in range(k + 1)]
    if width == 0:
        return {"bin_edges": edges, "assignments": [0] * len(values)}
    assignments = [min(int((v - lo) / width), k - 1) for v in values]
    return {"bin_edges": edges, "assignments": assignments}

def solve(payload):
    data = payload
    return bin_values(data["values"], data["bins"])
