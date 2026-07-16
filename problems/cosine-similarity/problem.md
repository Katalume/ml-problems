Cosine similarity measures the angle between two vectors, ignoring magnitude -
it is THE similarity function for embeddings and tf-idf vectors.

Compute `cos(a, b) = dot(a, b) / (||a|| * ||b||)` using Euclidean norms. If
either vector has norm 0, the similarity is defined as `0.0`.

## Input
`{"a": [float], "b": [float]}`

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"a":[1,0],"b":[0,1]}`
Output: `0.0` - orthogonal vectors.
