# Experiment 1: Skip List Student Database

## Aim
To implement a Skip List data structure in Python for efficiently managing a student database with operations such as insertion, searching, deletion, and display.

## Description
A Skip List is a probabilistic data structure that allows fast searching, insertion, and deletion of elements. It uses multiple levels of linked lists to improve searching efficiency.

In this experiment, a student database is implemented using a Skip List. Student records are stored in sorted order using roll numbers.

## Operations
- Insert student record.
- Search student using roll number.
- Delete student record.
- Display all student records.

## Algorithm
1. Create a Skip List with multiple levels.
2. Generate a random level for each new node.
3. Insert student records according to roll number.
4. Search for a student by traversing from the highest level.
5. Delete the required student record.
6. Display all records from the lowest level.

## Features
- Maintains student records in sorted order.
- Supports insertion, searching, and deletion.
- Uses random level generation.
- Provides efficient data access.

## Time Complexity
- Average Search: O(log n)
- Average Insertion: O(log n)
- Average Deletion: O(log n)
- Worst Case: O(n)

## Conclusion
The Skip List data structure was successfully implemented to manage a student database. Operations such as insertion, searching, deletion, and display were performed efficiently. Skip Lists provide a balanced and scalable approach for managing ordered data.
