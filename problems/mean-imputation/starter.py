import json
import sys

def impute(X):
    # TODO: column means over non-null entries; all-null column -> 0.0.
    return X

data = json.loads(sys.stdin.read())
print(json.dumps(impute(data["X"])))
