import math

def clip(gradient, max_norm):
    norm = math.sqrt(sum(g * g for g in gradient))
    if norm > max_norm and norm > 0:
        scale = max_norm / norm
        clipped = [round(g * scale, 4) for g in gradient]
    else:
        clipped = [round(float(g), 4) for g in gradient]
    return {"clipped": clipped, "original_norm": round(norm, 4)}

def solve(payload):
    data = payload
    return clip(data["gradient"], data["max_norm"])
