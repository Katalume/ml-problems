import json
import sys

def one_hot(values):
    # TODO: columns are the SORTED unique categories.
    return {"categories": [], "encoded": []}

data = json.loads(sys.stdin.read())
print(json.dumps(one_hot(data["values"])))
