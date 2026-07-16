
def class_weights(labels):
    # TODO: weight_c = n / (k * count_c) for observed classes.
    return {}

def solve(payload):
    data = payload
    return class_weights(data["labels"])
