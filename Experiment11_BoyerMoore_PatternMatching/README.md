# Experiment 11: Boyer-Moore Pattern Matching Algorithm

## Aim
To implement the Boyer-Moore pattern matching algorithm in Python to efficiently locate occurrences of a given pattern string within a larger text string.

## Description
The Boyer-Moore algorithm is an efficient string-matching algorithm. Unlike brute force methods, it compares characters from right to left and uses the Bad Character Heuristic to skip unnecessary comparisons.

When a mismatch occurs, the pattern is shifted based on the last occurrence of the mismatched character in the pattern.

## Algorithm
1. Preprocess the pattern to create the Bad Character table.
2. Align the pattern with the text.
3. Compare characters from right to left.
4. If all characters match, report the starting index.
5. If a mismatch occurs, use the Bad Character table to calculate the shift.
6. Continue until the pattern has been checked at all possible positions.

## Features
- Uses the Bad Character Heuristic.
- Compares characters from right to left.
- Skips unnecessary comparisons.
- Identifies all valid pattern occurrences.
- More efficient than basic brute force matching in many practical cases.

## Time Complexity
- Best Case: O(n/m)
- Worst Case: O(n × m)
- Average Case: Often sublinear in practice.

## Sample Input
```text
Text: ABACAABACCABACABAABB
Pattern: ABAC
```

## Sample Output
```text
Pattern found at index 0
Pattern found at index 10
```

## Conclusion
The Boyer-Moore Pattern Matching algorithm was successfully implemented using the Bad Character Heuristic. It skips unnecessary comparisons and locates pattern occurrences faster than the brute force approach in many cases.
