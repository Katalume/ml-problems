import json
import sys

def minmax_scale(X):
    # TODO: per column, (x - min) / (max - min); constant columns -> 0.0.
    # Round every value to 4 decimals.
    return X

data = json.loads(sys.stdin.read())
print(json.dumps(minmax_scale(data["X"])))
