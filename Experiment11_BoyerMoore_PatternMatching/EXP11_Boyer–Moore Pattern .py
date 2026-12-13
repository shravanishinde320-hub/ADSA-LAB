# Boyer-Moore Pattern Matching Algorithm
# Using Bad Character Heuristic

def badCharHeuristic(pattern):

    badChar = {}

    for i in range(len(pattern)):
        badChar[pattern[i]] = i

    return badChar

def boyerMooreSearch(text, pattern):

    n = len(text)
    m = len(pattern)

    if m == 0:
        print("Pattern cannot be empty.")
        return

    badChar = badCharHeuristic(pattern)

    shift = 0
    found = False

    while shift <= n - m:

        j = m - 1

        # Compare from right to left
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:

            print("Pattern found at index", shift)
            found = True

            shift += 1

        else:

            mismatch_char = text[shift + j]

            shift += max(
                1,
                j - badChar.get(mismatch_char, -1)
            )

    if not found:
        print("Pattern not found")

# Main Program
text = input("Enter the text: ")
pattern = input("Enter the pattern: ")

boyerMooreSearch(text, pattern)
