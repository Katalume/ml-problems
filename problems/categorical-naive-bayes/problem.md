When features are categories (color, browser, city), the right Naive Bayes is the categorical one. Fit from training rows of string features: class priors P(c) = count(c)/n, and per feature j the smoothed likelihood P(v | c, j) = (count of value v in feature j among class c + 1) / (class count + V_j), where V_j is the number of DISTINCT values of feature j seen in training. Classify each test row by the highest log posterior; unseen test values use the same formula with count 0. Ties -> smaller class.

## Input
Your `solve(payload)` function receives: `{"X_train": [[str]], "y_train": [int], "X_test": [[str]]}`.

## Output
A JSON list of predicted classes.

## Example
Input: `{"X_train":[["red","car"],["red","bike"],["blue","car"]],"y_train":[1,1,0],"X_test":[["red","car"]]}`
Output: `[1]`
