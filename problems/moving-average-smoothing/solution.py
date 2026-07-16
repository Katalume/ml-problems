
def moving_average(series, window):
    out = []
    running = sum(series[:window])
    out.append(round(running / window, 4))
    for i in range(window, len(series)):
        running += series[i] - series[i - window]
        out.append(round(running / window, 4))
    return out

def solve(payload):
    data = payload
    return moving_average(data["series"], data["window"])
