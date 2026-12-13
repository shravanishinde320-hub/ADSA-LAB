import random

MAX_LEVEL = 4

class Node:
    def __init__(self, roll, name, level):
        self.roll = roll
        self.name = name
        self.forward = [None] * (level + 1)

class SkipList:
    def __init__(self):
        self.header = Node(-1, "", MAX_LEVEL)
        self.level = 0

    def random_level(self):
        level = 0
        while random.random() < 0.5 and level < MAX_LEVEL:
            level += 1
        return level

    def insert(self, roll, name):
        update = [None] * (MAX_LEVEL + 1)
        current = self.header

        for i in range(self.level, -1, -1):
            while (current.forward[i] is not None and
                   current.forward[i].roll < roll):
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]

        if current and current.roll == roll:
            current.name = name
            print("Student record updated!")
            return

        new_level = self.random_level()

        if new_level > self.level:
            for i in range(self.level + 1, new_level + 1):
                update[i] = self.header
            self.level = new_level

        new_node = Node(roll, name, new_level)

        for i in range(new_level + 1):
            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node

        print("Student inserted successfully!")

    def search(self, roll):
        current = self.header

        for i in range(self.level, -1, -1):
            while (current.forward[i] is not None and
                   current.forward[i].roll < roll):
                current = current.forward[i]

        current = current.forward[0]

        if current and current.roll == roll:
            print("Student Found:", current.name)
        else:
            print("Student not found!")

    def delete(self, roll):
        update = [None] * (MAX_LEVEL + 1)
        current = self.header

        for i in range(self.level, -1, -1):
            while (current.forward[i] is not None and
                   current.forward[i].roll < roll):
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]

        if current and current.roll == roll:
            for i in range(self.level + 1):
                if update[i].forward[i] == current:
                    update[i].forward[i] = current.forward[i]

            while (self.level > 0 and
                   self.header.forward[self.level] is None):
                self.level -= 1

            print("Record deleted successfully!")
        else:
            print("Student not found!")

    def display(self):
        current = self.header.forward[0]

        if current is None:
            print("No student records found!")
            return

        print("\nRoll No     Name")
        print("--------------------")

        while current:
            print(current.roll, "       ", current.name)
            current = current.forward[0]

# Main Program
s = SkipList()

while True:
    print("\n--- Skip List Student Database ---")
    print("1. Insert Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Display Records")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        roll = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        s.insert(roll, name)

    elif choice == 2:
        roll = int(input("Enter Roll No: "))
        s.search(roll)

    elif choice == 3:
        roll = int(input("Enter Roll No: "))
        s.delete(roll)

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Program Ended!")
        break

    else:
        print("Invalid choice!")
