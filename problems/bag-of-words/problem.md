Bag-of-words is the original text representation: a document becomes its word
counts, word order be damned. It still powers plenty of production
classifiers.

**Tokenize** by lowercasing and splitting on runs of non-alphanumeric
characters (discard empties). The **vocabulary** is the sorted set of all
tokens across all documents. Each document becomes its token-count vector
over that vocabulary.

## Input
`{"docs": [str]}`

## Output
`{"vocabulary": [str], "counts": [[int]]}` - one count row per document.

## Example
Input: `{"docs":["the cat","the the dog"]}`
Output: `{"vocabulary":["cat","dog","the"],"counts":[[1,0,1],[0,1,2]]}`
