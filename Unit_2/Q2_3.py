
# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 2
# Question Number: 2.3

import math
import os
from datetime import datetime

# Get current file location
script_folder = os.path.dirname(os.path.abspath(__file__))

# Error log file path
error_file = os.path.join(script_folder, "error_log.txt")

# Store calculation history
history = []


# Log errors in a file
def log_error(error):

    with open(error_file, "a", encoding="utf-8") as file:
        file.write(str(datetime.now()))
        file.write(" : " + str(error) + "\n")


# Calculator function
def calculator():

    while True:

        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. View History")
        print("8. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 8:
                print("Calculator closed!")
                break

            if choice == 7:

                print("\n===== CALCULATION HISTORY =====")

                if not history:
                    print("No history available.")
                else:
                    for record in history:
                        print(record)

                continue

            if choice not in range(1, 7):
                raise ValueError("Invalid menu choice!")

            if choice == 6:

                number = float(input("Enter number: "))

                if number < 0:
                    raise ValueError(
                        "Square root of negative number is not allowed!"
                    )

                result = math.sqrt(number)
                expression = "Square Root of " + str(number)

            else:

                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == 1:
                    result = num1 + num2
                    expression = str(num1) + " + " + str(num2)

                elif choice == 2:
                    result = num1 - num2
                    expression = str(num1) + " - " + str(num2)

                elif choice == 3:
                    result = num1 * num2
                    expression = str(num1) + " * " + str(num2)

                elif choice == 4:

                    if num2 == 0:
                        raise ZeroDivisionError(
                            "Cannot divide by zero!"
                        )

                    result = num1 / num2
                    expression = str(num1) + " / " + str(num2)

                elif choice == 5:
                    result = math.pow(num1, num2)
                    expression = str(num1) + " ^ " + str(num2)

            print("Result:", result)

            history.append(
                expression + " = " + str(result)
            )

        except ValueError as error:

            print("Input Error:", error)
            log_error(error)

        except ZeroDivisionError as error:

            print("Math Error:", error)
            log_error(error)

        except OverflowError as error:

            print("Calculation Error:", error)
            log_error(error)

        except Exception as error:

            print("Unexpected Error:", error)
            log_error(error)


# Start calculator
calculator()
