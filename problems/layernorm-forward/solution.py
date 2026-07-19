import math

def solve(payload):
    data = payload
    out = []
    for row in data["X"]:
        d = len(row)
        mu = sum(row)/d
        var = sum((v-mu)**2 for v in row)/d
        out.append([round(data["gamma"][j]*((row[j]-mu)/math.sqrt(var+1e-5))+data["beta"][j], 4)
                    for j in range(d)])
    return out
