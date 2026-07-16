
def predict(train_docs, train_labels, test_docs):
    # TODO: Laplace-smoothed multinomial NB in log space; skip unknown tokens;
    # ties -> smallest class.
    return [0] * len(test_docs)

def solve(payload):
    data = payload
    return predict(data["train_docs"], data["train_labels"], data["test_docs"])
