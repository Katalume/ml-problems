import json
import sys

def best_split(values, labels):
    # TODO: candidates are midpoints between consecutive DISTINCT sorted values.
    # Weighted Gini; ties -> smallest threshold. Round outputs to 4 decimals.
    return {"threshold": 0.0, "gini": 1.0}

data = json.loads(sys.stdin.read())
print(json.dumps(best_split(data["values"], data["labels"])))
