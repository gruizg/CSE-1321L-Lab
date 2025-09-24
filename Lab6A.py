# Geshlee Ruiz
# 1321L Lab 6
# Fall 2025
print("Multiplication and Exponent Calculator")

while True:
    userChoice = int(input("Choose option 1 for Multiplication\n"
                           "Choose option 2 for Exponentiation\n"
                           "Choose option 3 to Exit\n"))

    print()
    match userChoice:
        case 1:
            operand1 = int(input("Enter an operand: "))
            operand2 = int(input("Enter the other operand: "))

            temp = 0
            solution = 0
            for i in range(operand2):
                for j in range(operand1):
                    temp += 1

                solution += temp
                temp = 0

            print(f"{operand1} x {operand2} = {solution}")

        case 2:
            base = int(input("Enter the base: "))
            exponent = int(input("Enter the exponent: "))

            temp = 0
            solution = 1

            for i in range(exponent):
                for j in range(base):
                    temp += solution
                solution = temp
                temp = 0

            print(f"{base}^({exponent}) = {solution}")

        case 3:
            break
        case _:
            print("Invalid Choice")

    print()

print("Closing the Calculator...")
