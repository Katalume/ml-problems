Vocabulary building starts with frequency counting. Tokenize by lowercasing and splitting on runs of non-alphanumeric characters, count the words, and return the k most frequent as [word, count] pairs - ordered by count descending, ties broken alphabetically.

## Input
Your `solve(payload)` function receives: `{"text": str, "k": int}`.

## Output
A JSON list of [word, count] pairs, length min(k, distinct words).

## Example
Input: `{"text":"the cat and the dog and the bird","k":2}`
Output: `[["the",3],["and",2]]`
