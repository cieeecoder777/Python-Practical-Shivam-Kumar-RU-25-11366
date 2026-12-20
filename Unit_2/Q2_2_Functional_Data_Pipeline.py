# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 2
# Question Number: 2.2

operations = 0

def fib(n):
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(a, target, low=0, high=None):
    if high is None:
        high = len(a) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if a[mid] == target:
        return mid
    if target < a[mid]:
        return binary_search(a, target, low, mid - 1)
    return binary_search(a, target, mid + 1, high)

def greet(name="Student"):
    global operations
    operations += 1
    print("Hello", name)

def show_item(item, message="Value"):
    print(message + ":", item)

while True:
    print("\n1.Fibonacci 2.Factorial 3.List sum 4.Binary search 5.Pipeline 6.Exit")
    choice = input("Choice: ")
    try:
        if choice == "1":
            n = int(input("n: "))
            print([fib(i) for i in range(n)])
        elif choice == "2":
            print(factorial(int(input("n: "))))
        elif choice == "3":
            a = list(map(int, input("Numbers: ").split()))
            print("Sum:", recursive_sum(a))
        elif choice == "4":
            a = sorted(map(int, input("Numbers: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", a, "Index:", binary_search(a, target))
        elif choice == "5":
            a = list(map(int, input("Numbers: ").split()))
            clean = list(filter(lambda x: x >= 0, a))
            evens = list(filter(lambda x: x % 2 == 0, clean))
            print("Clean:", clean, "Evens:", evens)
            print("Squared:", list(map(lambda x: x ** 2, evens)))
            print("Discounted (10%):", list(map(lambda x: round(x * .9, 2), evens)))
            greet()
            show_item(operations, message="Operations executed")
        elif choice == "6":
            break
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter valid numeric input.")
