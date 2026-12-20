# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt 7.Log 8.Sin 9.Show history 0.Exit")
    choice = input("Choice: ")
    try:
        if choice == "0":
            break
        if choice == "9":
            print("History:", history)
            continue

        if choice in ("6", "7", "8"):
            x = float(input("Enter number: "))
            if choice == "6":
                if x < 0:
                    raise NegativeSqrtError("Square root of negative number is not real")
                result = math.sqrt(x)
            elif choice == "7":
                result = math.log(x)
            else:
                result = math.sin(math.radians(x))
        else:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1": result = a + b
            elif choice == "2": result = a - b
            elif choice == "3": result = a * b
            elif choice == "4": result = a / b
            elif choice == "5": result = a ** b
            else:
                print("Invalid choice")
                continue
        print("Result:", result)
        history.append((choice, result))
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as e:
        print("Error:", e)
    else:
        print("Calculation completed.")
    finally:
        print("Calculator audit: operation attempt finished.")
