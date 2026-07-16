
def dbscan(X, eps, min_pts):
    # TODO: neighbourhood includes self, <= eps; BFS from core points in
    # index order; border points join but do not expand; noise -> -1.
    return [-1] * len(X)

def solve(payload):
    data = payload
    return dbscan(data["X"], data["eps"], data["min_pts"])
