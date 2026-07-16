
def forward(W1, b1, W2, b2, X):
    # TODO: relu hidden layer, stable softmax output, first-argmax preds.
    return {"probs": [], "preds": []}

def solve(payload):
    data = payload
    return forward(data["W1"], data["b1"], data["W2"], data["b2"], data["X"])
