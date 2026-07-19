
def solve(payload):
    data = payload
    best = data["losses"][0]; best_e = 0; wait = 0
    stopped = len(data["losses"]) - 1
    for e, l in enumerate(data["losses"]):
        if e == 0: continue
        if l < best - data["min_delta"]:
            best, best_e, wait = l, e, 0
        else:
            wait += 1
            if wait >= data["patience"]:
                stopped = e
                break
    if data["losses"][0] <= best: pass
    return {"stopped_at": stopped, "best_epoch": best_e, "best_loss": round(best,6)}
