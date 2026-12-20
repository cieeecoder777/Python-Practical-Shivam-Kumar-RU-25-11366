# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 1
# Question Number: 1.1

import math

while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Exit")
    choice = input("Enter choice: ")
    if not choice.isdigit():
        print("Enter a valid number.")
        continue
    choice = int(choice)

    if choice == 1:
        n = int(input("Enter number: "))
        factors = []
        x = abs(n)
        d = 2
        while x > 1:
            if x % d == 0:
                factors.append(d)
                x //= d
            else:
                d += 1
        prime = n > 1 and len(factors) == 1 and factors[0] == n
        print("Prime:", prime, "Prime factors:", factors)

    elif choice == 2:
        n = int(input("Enter number: "))
        s = str(n)
        print("Armstrong:", n >= 0 and sum(int(c) ** len(s) for c in s) == n)
        print("Palindrome:", s == s[::-1])

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        g = math.gcd(a, b)
        l = abs(a * b) // g if g else 0
        print("GCD:", g, "LCM:", l)

    elif choice == 4:
        rows = int(input("Rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        break
    else:
        pass
        print("Invalid choice. Try again.")
