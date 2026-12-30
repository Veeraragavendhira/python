# try:
#     a = 10
#     b = 0
#     print(a / b)
# except:
#     print("Division by zero is not allowed.")
# print("code executed")



try:
    num = int(input("Enter Number: "))
    print(10 / num)
except ValueError:
    print("Invalid Input")
except ZeroDivisionError:
    print("Cannot divide by zero")
