# Experiment 10: Brute Force Pattern Matching

## Aim
To implement the Brute Force Pattern Matching algorithm in Python to locate all occurrences of a given pattern within a larger text string.

## Description
Brute Force Pattern Matching is a simple string-matching algorithm. It compares the pattern with the text character by character at every possible position.

If all characters match, the algorithm reports the starting index of the pattern.

## Algorithm
1. Read the text and pattern.
2. Calculate the lengths of the text and pattern.
3. Start checking from the first position of the text.
4. Compare the pattern characters with the corresponding text characters.
5. If all characters match, report the starting index.
6. Move to the next possible position.
7. Repeat until all positions are checked.

## Features
- Finds all occurrences of a pattern.
- Uses character-by-character comparison.
- Simple and easy to implement.
- Provides a foundation for advanced pattern-matching algorithms.

## Time Complexity
O(n × m), where n is the length of the text and m is the length of the pattern.

## Sample Input
```text
Text: AABAACAADAABAABA
Pattern: AABA
```

## Sample Output
```text
Pattern found at index 0
Pattern found at index 9
Pattern found at index 12
```

## Conclusion
The Brute Force Pattern Matching algorithm was successfully implemented to identify all occurrences of a pattern in a given text. Although simple, the method can be inefficient for large texts and long patterns.
