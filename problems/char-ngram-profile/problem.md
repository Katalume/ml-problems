Character n-grams survive typos and unknown words, which is why language identifiers and fuzzy matchers rely on them. Lowercase the input string, keep only [a-z0-9] characters (drop everything else), slide a window of size n, and return the n-gram counts as an object sorted is not required - JSON objects compare by content.

## Input
Your `solve(payload)` function receives: `{"text": str, "n": int}` with n >= 1.

## Output
A JSON object mapping each n-gram to its count.

## Example
Input: `{"text":"Banana!","n":2}`
Output: `{"ba":1,"an":2,"na":2}`
