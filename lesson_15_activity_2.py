try:
    num1,num2 = eval(input("Enter two numbers , separated by a comma: "))
    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Division by zero is error !!")

except SyntaxError:
    print("Comma is missing between the two numbers !!")

except :
    print("Some other error has occurred !!")

else:
    print("No exceptions")

finally:
    print("Execution completed !!")