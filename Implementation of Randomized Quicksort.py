# Compares the work of the Randomized and Deterministic Quicksort algorithm in terms of performance and execution time.
# It can be manually inputted with an array or the automated testing of datasets of varying sizes to examine the efficiency of sorting.

import random
import time

# Defining Randomized Quicksort using a random pivot for each partition
def randomized_quicksort(arr):
    if len(arr) <= 1:
        return arr
    # Selecting a random pivot element
    pivot = random.choice(arr)
    # Partitioning elements into left, middle, and right subarrays
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    # Recursively sorting and combining subarrays
    return randomized_quicksort(left) + middle + randomized_quicksort(right)

# Defining Deterministic Quicksort using the first element as pivot
def deterministic_quicksort(arr):
    if len(arr) <= 1:
        return arr
    # Choosing the first element as pivot
    pivot = arr[0]
    # Dividing remaining elements into left and right partitions
    left = [x for x in arr[1:] if x < pivot]
    right = [x for x in arr[1:] if x >= pivot]
    # Recursively sorting and combining results
    return deterministic_quicksort(left) + [pivot] + deterministic_quicksort(right)

# Comparing both algorithms by execution time and sorted results
def compare_algorithms(arr):
    print("\nSorting in Progress")

    # Measuring time for Randomized Quicksort
    start = time.time()
    rand_sorted = randomized_quicksort(arr.copy())
    rand_time = time.time() - start

    # Measuring time for Deterministic Quicksort
    start = time.time()
    det_sorted = deterministic_quicksort(arr.copy())
    det_time = time.time() - start

    # Displaying sorted arrays and performance results
    print("\nResults")
    print(f"Original Array: {arr}")
    print(f"Randomized Quicksort Result: {rand_sorted}")
    print(f"Deterministic Quicksort Result: {det_sorted}")
    print(f"\nExecution Time:")
    print(f"Randomized Quicksort: {rand_time:.6f} seconds")
    print(f"Deterministic Quicksort: {det_time:.6f} seconds")

# Running automated tests to analyze performance on different input sizes
def test_performance_auto():
    print("\nAutomated Performance Test")
    sizes = [1000, 5000, 10000, 20000]
    for n in sizes:
        # Generating random integer datasets
        test_data = [random.randint(0, 10000) for _ in range(n)]

        # Measuring time for Randomized Quicksort
        start = time.time()
        randomized_quicksort(test_data.copy())
        rand_time = time.time() - start

        # Measuring time for Deterministic Quicksort
        start = time.time()
        deterministic_quicksort(test_data.copy())
        det_time = time.time() - start

        # Printing comparative performance results
        print(f"n={n}: Randomized={rand_time:.5f}s | Deterministic={det_time:.5f}s")

# Starting the main program execution
if __name__ == "__main__":
    print("Randomized vs Deterministic Quicksort")
    print("1. Enter custom array for sorting")
    print("2. Run automated performance test")
    choice = input("Select an option (1 or 2): ")

    # Handling user input for custom array testing
    if choice == "1":
        user_input = input("\nEnter numbers separated by spaces: ")
        try:
            arr = [int(x) for x in user_input.split()]
            if not arr:
                print("Empty input detected. Please enter at least one number.")
            else:
                compare_algorithms(arr)
        except ValueError:
            print("Invalid input. Please enter only integer values.")

    # Running automated testing for performance analysis
    elif choice == "2":
        test_performance_auto()
    else:
        # Displaying message for invalid selection
        print("Invalid selection. Please restart the program and choose 1 or 2.")
