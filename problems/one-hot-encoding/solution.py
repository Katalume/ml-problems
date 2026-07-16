import json
import sys

def one_hot(values):
    cats = sorted(set(values))
    index = {c: i for i, c in enumerate(cats)}
    encoded = []
    for v in values:
        row = [0] * len(cats)
        row[index[v]] = 1
        encoded.append(row)
    return {"categories": cats, "encoded": encoded}

data = json.loads(sys.stdin.read())
print(json.dumps(one_hot(data["values"])))
