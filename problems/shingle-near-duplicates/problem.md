Search engines catch copied pages by shingling: represent each document as its set of k-word shingles (consecutive token windows) and compare sets with Jaccard similarity. Tokenize (lowercase, non-alphanumeric split), build k-shingle sets (documents with fewer than k tokens get an empty set), and return every pair [i, j] (i < j) whose Jaccard similarity is >= threshold, sorted by i then j. Two empty sets have similarity 0 for this task.

## Input
Your `solve(payload)` function receives: `{"docs": [str], "k": int, "threshold": float}`.

## Output
A JSON list of [i, j] near-duplicate pairs.

## Example
Input: `{"docs":["the quick brown fox jumps","the quick brown fox leaps","completely different text here"],"k":3,"threshold":0.3}`
Output: `[[0,1]]`
