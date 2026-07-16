Market-basket analysis asks: which items co-occur more often than
`min_support` times? Apriori answers with a level-wise search built on one
observation - every subset of a frequent itemset is frequent.

Given transactions (lists of item strings) and an integer `min_support`:

- Level 1: single items with support (number of transactions containing the
  itemset) `>= min_support`.
- Level k: candidates join two frequent (k-1)-itemsets (sorted tuples) that
  agree on their first k-2 items; discard candidates having any (k-1)-subset
  that is not frequent; keep those with support `>= min_support`.
- Stop when a level is empty.

Output all frequent itemsets ordered by size, then lexicographically.

## Input
`{"transactions": [[str]], "min_support": int}`

## Output
A JSON list of `{"items": [str], "support": int}` objects (items sorted).

## Example
Input: `{"transactions":[["a","b"],["a","c"],["a","b","c"]],"min_support":2}`
Output: `[{"items":["a"],"support":3},{"items":["b"],"support":2},{"items":["c"],"support":2},{"items":["a","b"],"support":2},{"items":["a","c"],"support":2}]`
