# Experiment 13: Huffman Coding Algorithm for Data Compression

## Aim
To implement the Huffman Coding algorithm in Python for efficient lossless data compression by assigning variable-length binary codes to characters based on their frequencies.

## Description
Huffman Coding is a greedy algorithm used for lossless data compression. It generates optimal prefix-free binary codes based on character frequencies.

Characters with higher frequencies receive shorter binary codes, while characters with lower frequencies receive longer binary codes.

## Algorithm
1. Calculate the frequency of each character.
2. Create a leaf node for each character.
3. Insert all nodes into a min-priority queue.
4. Extract the two nodes with the smallest frequencies.
5. Combine them to create a new internal node.
6. Insert the new node back into the priority queue.
7. Repeat until only one node remains.
8. Traverse the Huffman tree to generate binary codes.

## Features
- Implements lossless data compression.
- Uses a greedy algorithm.
- Uses a binary tree and priority queue.
- Generates prefix-free binary codes.
- Assigns shorter codes to frequently occurring characters.

## Time Complexity
O(n log n), where n is the number of distinct characters.

## Expected Observations
- Characters with higher frequency have shorter binary codes.
- Generated codes are prefix-free.
- Compression efficiency increases for skewed frequency distributions.

## Conclusion
Huffman Coding was successfully implemented to generate optimal prefix-free binary codes based on character frequencies. The algorithm reduces the number of bits required to represent frequently occurring characters and demonstrates the principle of lossless data compression.
