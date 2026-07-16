
def dtw(a, b):
    # TODO: DP with |a_i - b_j| local cost; infinity padding; rolling rows.
    return 0.0

def solve(payload):
    data = payload
    return dtw(data["a"], data["b"])
