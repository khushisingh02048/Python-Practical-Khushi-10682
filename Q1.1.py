 
# Name: Khushi
# Roll Number: 10682
# Unit: 1
# Question: 1.1
# Program: Menu-Driven Number Theory & Pattern Suite

import math

while True:

    print("\n========== NUMBER THEORY MENU ==========")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Validate menu choice
    try:
        choice = int(choice)
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if choice == 1:

        try:
            num = int(input("Enter a positive integer: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if num <= 0:
            print("Number must be positive.")
            continue

        # Prime number checking
        if num > 1:
            is_prime = True

            for i in range(2, int(math.sqrt(num)) + 1):
                if num % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(num, "is a Prime Number.")
            else:
                print(num, "is not a Prime Number.")
        else:
            print(num, "is not a Prime Number.")

        # Finding prime factors
        print("Prime Factors:", end=" ")
        n = num
        factor = 2

        while factor <= n:
            if n % factor == 0:
                print(factor, end=" ")
                n = n // factor
            else:
                factor += 1

        print()

    elif choice == 2:

        try:
            num = int(input("Enter a non-negative integer: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if num < 0:
            print("Please enter a non-negative number.")
            continue

        # Armstrong number checking
        temp = num
        digits = len(str(num))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if total == num:
            print(num, "is an Armstrong Number.")
        else:
            print(num, "is not an Armstrong Number.")

        # Palindrome number checking
        reversed_num = int(str(num)[::-1])

        if num == reversed_num:
            print(num, "is a Palindrome Number.")
        else:
            print(num, "is not a Palindrome Number.")

    elif choice == 3:

        try:
            a = int(input("Enter first positive integer: "))
            b = int(input("Enter second positive integer: "))
        except ValueError:
            print("Please enter valid integers.")
            continue

        if a <= 0 or b <= 0:
            print("Both numbers must be positive.")
            continue

        # GCD using modulo operator
        x, y = a, b

        while y != 0:
            x, y = y, x % y

        gcd = x

        # LCM using multiplication and division
        lcm = (a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:

        try:
            rows = int(input("Enter number of rows: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if rows <= 0 or rows > 20:
            print("Enter rows between 1 and 20.")
            continue

        # Numeric pyramid using nested loops
        for i in range(1, rows + 1):

            for j in range(1, rows - i + 1):
                print(" ", end="")

            for j in range(1, i + 1):
                print(j, end=" ")

            print()

    elif choice == 5:
        print("This option is reserved for future use.")
        pass

    elif choice == 6:
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
        continue
