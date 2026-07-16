import json
import sys

def predict(X_train, y_train, X_test, k):
    # TODO: for each test point, find the k nearest training points by
    # Euclidean distance and return the majority label.
    # Ties: earlier training point wins on distance; smallest label wins a vote.
    return []

data = json.loads(sys.stdin.read())
print(json.dumps(predict(data["X_train"], data["y_train"], data["X_test"], data["k"])))
