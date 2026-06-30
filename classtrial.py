num1 = float(input("Enter the first number:"))
operator = input ("Enter an operator(+,-,*,/):")
num2 = float(input("Enter the second number:"))

print("\n---Result---")

if operator == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

elif operator == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

elif operator == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

elif operator == "/":
    if num2 == 0:
        print("Error")
    else: result = num1 / num2
    print(result)
iiii