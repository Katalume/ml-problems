
def edit_distance(a, b):
    # TODO: Levenshtein DP; rolling rows recommended for 1000-char inputs.
    return 0

def solve(payload):
    data = payload
    return edit_distance(data["a"], data["b"])
