
def moving_average(series, window):
    # TODO: sliding running sum; n - w + 1 outputs rounded to 4 decimals.
    return []

def solve(payload):
    data = payload
    return moving_average(data["series"], data["window"])
