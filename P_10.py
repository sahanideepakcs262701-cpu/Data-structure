class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        if self.table[index] is None:
            self.table[index] = (key, value)
            print("Inserted successfully")
        else:
            print("Position already occupied")

    def delete(self, key):
        index = self.hash_function(key)
        if self.table[index] is not None and self.table[index][0] == key:
            self.table[index] = None
            print("Deleted successfully")
        else:
            print("Key not found")

    def traverse(self):
        print("\nHash Table:")
        for i in range(self.size):
            if self.table[i] is not None:
                print(f"Index {i}: Key = {self.table[i][0]}, Value = {self.table[i][1]}")
            else:
                print(f"Index {i}: Empty")


size = int(input("Enter hash table size: "))
ht = HashTable(size)

while True:
    print("\n1. Insert")
    print("2. Delete")
    print("3. Traverse")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter key: "))
        value = input("Enter value: ")
        ht.insert(key, value)

    elif choice == 2:
        key = int(input("Enter key to delete: "))
        ht.delete(key)

    elif choice == 3:
        ht.traverse()

    elif choice == 4:
        print("Program terminated")
        break

    else:
        print("Invalid choice")
