# Brute Force Pattern Matching Algorithm

def bruteForceMatch(text, pattern):

    n = len(text)
    m = len(pattern)
    found = False

    for i in range(n - m + 1):

        j = 0

        # Compare characters one by one
        while j < m and text[i + j] == pattern[j]:
            j += 1

        # If all characters match
        if j == m:
            print("Pattern found at index", i)
            found = True

    if not found:
        print("Pattern not found")

# Main Program
text = input("Enter the text: ")
pattern = input("Enter the pattern: ")

if pattern == "":
    print("Pattern cannot be empty.")
else:
    bruteForceMatch(text, pattern)
