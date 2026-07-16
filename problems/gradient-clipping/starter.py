
def clip(gradient, max_norm):
    # TODO: rescale by max_norm / norm only when norm > max_norm.
    return {"clipped": gradient, "original_norm": 0.0}

def solve(payload):
    data = payload
    return clip(data["gradient"], data["max_norm"])
