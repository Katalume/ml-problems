import json
import sys

def standardize(X):
    # TODO: per column, z = (x - mean) / population_std, constant columns -> 0.0.
    # Round every value to 4 decimals.
    return X

data = json.loads(sys.stdin.read())
print(json.dumps(standardize(data["X"])))
