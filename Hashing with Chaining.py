# Shows the use of a hash table with chaining as a hash collider.
# It allows the operations of insertion, searching, deletion, and display and manages effectively collisions using linked lists internally in each bucket.

# Implementing Hash Table with Chaining
class HashTable:
    # Initializing hash table with specified size
    def __init__(self, size=10):
        self.size = size
        # Creating a list of empty lists to represent buckets
        self.table = [[] for _ in range(size)]

    # Defining hash function using modular arithmetic
    def hash_function(self, key):
        return hash(key) % self.size

    # Inserting key-value pair into the hash table
    def insert(self, key, value):
        index = self.hash_function(key)
        bucket = self.table[index]

        # Updating value if key already exists in the bucket
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        # Appending new key-value pair if not present
        bucket.append((key, value))

    # Searching for a key and returning its value
    def search(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]

        # Traversing bucket to find the matching key
        for k, v in bucket:
            if k == key:
                return v
        # Returning None if key not found
        return None

    # Deleting a key-value pair from the hash table
    def delete(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]

        # Searching for key and removing it if found
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return True
        # Returning False if key not found
        return False

    # Displaying current state of the hash table
    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"Bucket {i}: {bucket}")


# Defining main function for user interaction
def main():
    print("Hash Table with Chaining")
    # Taking user input for table size
    table_size = int(input("Enter hash table size: "))
    ht = HashTable(table_size)

    # Running menu-driven loop for user operations
    while True:
        print("\n1. Insert\n2. Search\n3. Delete\n4. Display\n5. Exit")
        choice = input("Select an option: ")

        # Inserting key-value pair
        if choice == "1":
            key = input("Enter key: ")
            value = input("Enter value: ")
            ht.insert(key, value)
            print("Key-value pair inserted successfully.")

        # Searching for a key in the table
        elif choice == "2":
            key = input("Enter key to search: ")
            result = ht.search(key)
            if result is not None:
                print(f"Value found: {result}")
            else:
                print("Key not found in hash table.")

        # Deleting a key from the table
        elif choice == "3":
            key = input("Enter key to delete: ")
            if ht.delete(key):
                print("Key deleted successfully.")
            else:
                print("Key not found.")

        # Displaying entire hash table
        elif choice == "4":
            print("\nCurrent Hash Table")
            ht.display()

        # Exiting the program
        elif choice == "5":
            print("Exiting program.")
            break

        # Handling invalid input
        else:
            print("Invalid choice. Please select a valid option.")


# Executing main function
if __name__ == "__main__":
    main()
