
def cov_corr(X):
    # TODO: sample covariance (n-1) and correlation; round at the end.
    return {"cov": [], "corr": []}

def solve(payload):
    data = payload
    return cov_corr(data["X"])
