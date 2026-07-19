'People who bought X also bought Y' runs on item-item similarity. Ratings R (users x items) contain nulls. Similarity between items a and b: cosine over the users who rated BOTH (0 if none, or if either co-rated vector has zero norm). For each query [user, item]: take the k most similar items that this user HAS rated with similarity > 0 (order by similarity descending, ties by smaller item index), and predict sum(sim*rating)/sum(sim); with no usable neighbours, fall back to the item's observed mean, then the user's observed mean, then 3.0. Round predictions to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"R": [[float | null]], "queries": [[int, int]], "k": int}`.

## Output
A JSON list of predicted ratings.

## Example
Input: `{"R":[[5,4,null],[4,5,2],[2,1,5]],"queries":[[0,2]],"k":2}`
Output: `[4.5777]`
