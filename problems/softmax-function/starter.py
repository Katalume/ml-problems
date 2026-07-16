
def softmax(logits):
    # TODO: subtract max, exponentiate, normalize; round to 4 decimals.
    return [0.0] * len(logits)

def solve(payload):
    data = payload
    return softmax(data["logits"])
