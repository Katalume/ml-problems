
def iou(a, b):
    # TODO: clamp intersection to >= 0; IoU = inter / (areaA + areaB - inter).
    return 0.0

def solve(payload):
    data = payload
    return iou(data["box_a"], data["box_b"])
