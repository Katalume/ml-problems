
def solve(payload):
    data = payload
    cell = [[0.0,0.0],[0.0,0.0]]
    for t, p in zip(data["y_true"], data["y_pred"]):
        cell[t][p] += data["costs"][t][p]
    total = sum(v for row in cell for v in row)
    worst, wv = [0,0], -1.0
    for i2 in range(2):
        for j in range(2):
            if cell[i2][j] > wv:
                worst, wv = [i2, j], cell[i2][j]
    return {"total": round(total,4), "average": round(total/len(data["y_true"]),4), "worst_cell": worst}
