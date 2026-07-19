Frequency encoding replaces each category with how often it appears - a one-column alternative to one-hot that tree models love. Given a list of category strings, map each value to its relative frequency count/n, rounded to 4 decimals, preserving input order.

## Input
Your `solve(payload)` function receives: `{"values": [str]}`.

## Output
A JSON list of frequencies aligned with the input.

## Example
Input: `{"values":["a","b","a","c","a"]}`
Output: `[0.6,0.2,0.6,0.2,0.6]`
