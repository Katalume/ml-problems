
def bin_values(values, k):
    # TODO: equal-width bins over [min, max]; clamp top; width-0 -> bin 0.
    return {"bin_edges": [], "assignments": []}

def solve(payload):
    data = payload
    return bin_values(data["values"], data["bins"])
