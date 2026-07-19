
def solve(payload):
    data = payload
    def gini(labels):
        n = len(labels)
        if n == 0: return 0.0
        p1 = sum(labels)/n
        return 1 - p1*p1 - (1-p1)*(1-p1)
    def majority(labels):
        ones = sum(labels)
        return 1 if ones > len(labels)-ones else 0
    def best_split(rows, labels):
        n, d = len(rows), len(rows[0])
        best = None
        for f in range(d):
            vals = sorted(set(r[f] for r in rows))
            for a, b in zip(vals, vals[1:]):
                t = (a+b)/2
                li = [labels[i] for i in range(n) if rows[i][f] <= t]
                ri = [labels[i] for i in range(n) if rows[i][f] > t]
                score = len(li)/n*gini(li) + len(ri)/n*gini(ri)
                key = (score, f, t)
                if best is None or key < best:
                    best = key
        return best
    def grow(rows, labels, depth):
        if depth == 0 or gini(labels) == 0 or best_split(rows, labels) is None:
            return ("leaf", majority(labels))
        _, f, t = best_split(rows, labels)
        lrows = [r for r in rows if r[f] <= t]; llab = [labels[i] for i, r in enumerate(rows) if r[f] <= t]
        rrows = [r for r in rows if r[f] > t]; rlab = [labels[i] for i, r in enumerate(rows) if r[f] > t]
        return ("node", f, t, grow(lrows, llab, depth-1), grow(rrows, rlab, depth-1))
    tree = grow(data["X_train"], data["y_train"], 2)
    def predict(node, x):
        while node[0] == "node":
            node = node[3] if x[node[1]] <= node[2] else node[4]
        return node[1]
    return [predict(tree, x) for x in data["X_test"]]
