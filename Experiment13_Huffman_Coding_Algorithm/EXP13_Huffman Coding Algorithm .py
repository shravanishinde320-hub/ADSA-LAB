# Huffman Coding Algorithm for Data Compression
import heapq
# Create a Huffman Tree Node
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

# Generate Huffman Codes
def printCodes(root, code, huffman_codes):
    if root is None:
        return

    # If leaf node, store character and code
    if root.left is None and root.right is None:
        huffman_codes[root.char] = code if code else "0"
        return

    # Left edge = 0
    printCodes(root.left, code + "0", huffman_codes)

    # Right edge = 1
    printCodes(root.right, code + "1", huffman_codes)

# Build Huffman Tree
def huffmanCoding(text):

    if not text:
        print("Input text cannot be empty.")
        return

    # Calculate character frequencies
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    # Create min-priority queue
    heap = []

    for char, freq in frequency.items():
        heapq.heappush(heap, Node(char, freq))

    # Combine two minimum-frequency nodes
    while len(heap) > 1:

        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        newNode = Node(None, left.freq + right.freq)
        newNode.left = left
        newNode.right = right

        heapq.heappush(heap, newNode)

    # Remaining node is the root
    root = heap[0]

    # Generate Huffman Codes
    huffman_codes = {}
    printCodes(root, "", huffman_codes)

    print("\nHuffman Codes:")

    for char, code in sorted(huffman_codes.items()):
        print(char, ":", code)

    # Encode the input text
    encoded_text = ""

    for char in text:
        encoded_text += huffman_codes[char]

    print("\nOriginal Text:", text)
    print("Encoded Text:", encoded_text)

# Main Program
text = input("Enter the text: ")

huffmanCoding(text)
