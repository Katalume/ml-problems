Classic NLP pipelines drop high-frequency function words before counting features. Tokenize the text (lowercase, split on non-alphanumeric runs), remove every token in the given stopword list, and return the surviving tokens in their original order plus the fraction removed.

## Input
Your `solve(payload)` function receives: `{"text": str, "stopwords": [str]}`.

## Output
`{"tokens": [str], "removed_ratio": float}` - ratio of removed tokens rounded to 4 decimals (0.0 for empty text).

## Example
Input: `{"text":"The cat sat on the mat","stopwords":["the","on"]}`
Output: `{"tokens":["cat","sat","mat"],"removed_ratio":0.5}`
