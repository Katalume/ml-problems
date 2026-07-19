
def solve(payload):
    data = payload
    mu, P = data["mu0"], data["P0"]
    ms, vs = [], []
    for z in data["z"]:
        P = P + data["Q"]
        K = P/(P + data["R"])
        mu = mu + K*(z - mu)
        P = (1-K)*P
        ms.append(round(mu,4)); vs.append(round(P,4))
    return {"means": ms, "variances": vs}
