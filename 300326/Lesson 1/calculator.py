#inputs

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

option = input("Choose an operation (addition, subtraction, multiplication, division): ").lower()


#addition
if option == "addition":
    addition = num1 + num2
print("The sum of", num1, "and", num2, "is:", addition)

#subtraction
if option == "subtraction":
    subtraction = num1 - num2
    print("The difference of", num1, "and", num2, "is:", subtraction)

#multiplication
if option == "multiplication":
    multiplication = num1 * num2
    print("The product of", num1, "and", num2, "is:", multiplication)



#division
if option == "division":
    if num2 != 0:
        division = num1 / num2
        print("The quotient of", num1, "and", num2, "is:", division)
    else:
        print("Error: Division by zero is not allowed.")

#run the code and test it with different inputs to see how it works.

