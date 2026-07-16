
def farthest_first(X, k, start_index):
    # TODO: greedy max-min-distance selection; ties -> smallest index.
    return [start_index]

def solve(payload):
    data = payload
    return farthest_first(data["X"], data["k"], data["start_index"])
