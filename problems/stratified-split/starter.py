
def stratified(y, test_ratio):
    # TODO: per class tail-split, then sort both outputs ascending.
    return {"train_idx": [], "test_idx": []}

def solve(payload):
    data = payload
    return stratified(data["y"], data["test_ratio"])
