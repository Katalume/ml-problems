The Dice coefficient 2|A intersect B| / (|A| + |B|) is the standard overlap score for image segmentation masks. Given two binary masks as equal-length 0/1 lists, compute Dice over the sets of positive positions; if both masks are empty the score is defined as 1.0.

## Input
Your `solve(payload)` function receives: `{"mask_a": [int], "mask_b": [int]}` with 0/1 entries.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"mask_a":[1,1,0,0],"mask_b":[1,0,0,0]}`
Output: `0.6667`
