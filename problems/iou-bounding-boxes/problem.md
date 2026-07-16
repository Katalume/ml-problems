IoU is the standard overlap score in object detection - it decides whether a
predicted bounding box counts as a hit.

Boxes are axis-aligned `[x1, y1, x2, y2]` (top-left and bottom-right corners).
Compute:

```
inter = max(0, min(ax2, bx2) - max(ax1, bx1)) * max(0, min(ay2, by2) - max(ay1, by1))
union = areaA + areaB - inter
IoU   = inter / union
```

## Input
`{"box_a": [float], "box_b": [float]}`

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"box_a":[0,0,2,2],"box_b":[1,1,3,3]}`
Output: `0.1429` - overlap 1, union 7.
