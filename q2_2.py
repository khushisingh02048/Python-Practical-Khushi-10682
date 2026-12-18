
# Question 2.2: Functional Data Pipeline & Recursive Toolkit

total_operations = 0

# Recursive Fibonacci
def fibonacci(n):
    global total_operations
    total_operations += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    global total_operations
    total_operations += 1

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)

    else:
        return binary_search(arr, target, mid + 1, high)


# Default and Keyword Arguments
def greet(name="Student", course="Python"):
    print("Hello", name)
    print("Course:", course)


# Local and Global Scope
def operation():
    global total_operations
    local_count = 1
    total_operations += local_count

    print("Local operation count:", local_count)


# Data Transformation Pipeline
def data_pipeline(numbers):

    clean = list(filter(lambda x: x >= 0, numbers))

    evens = list(filter(lambda x: x % 2 == 0, clean))

    discounted = list(map(lambda x: x * 0.9, evens))

    squared = list(map(lambda x: x ** 2, evens))

    print("Original List:", numbers)
    print("After Removing Negative Numbers:", clean)
    print("Even Numbers:", evens)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main Menu
while True:

    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":
            n = int(input("Enter number: "))

            if n < 0:
                print("Enter a non-negative number.")
            else:
                print("Fibonacci:", [fibonacci(i) for i in range(n)])

        elif choice == "2":
            n = int(input("Enter number: "))

            if n < 0:
                print("Enter a non-negative number.")
            else:
                print("Factorial:", factorial(n))

        elif choice == "3":
            numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

            print("Sum:", recursive_sum(numbers))

        elif choice == "4":
            arr = list(map(int, input("Enter sorted numbers: ").split()))

            target = int(input("Enter number to search: "))

            print("Index:", binary_search(arr, target, 0, len(arr) - 1))

        elif choice == "5":
            greet()
            greet(name="Rahul", course="Python Programming")

        elif choice == "6":
            operation()
            print("Global total operations:", total_operations)

        elif choice == "7":
            numbers = list(map(int, input("Enter numbers: ").split()))

            data_pipeline(numbers)

        elif choice == "8":
            print("Program exited.")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid input.")
