
def calulator(operator,num1,num2):
 if operator == "+":
  result = num1+num2
  print(f"Answer = {result}")
 elif operator == "-":
  result = num1-num2
  print(f"Answer = {result}")
 elif operator == "*":
  result = num1*num2
  print(f"Answer = {result}")
 elif operator == "/":
  result = num1/num2
  print(f"Answer = {result}")
 else:
  print(f"invalid operator {operator}")

operator = input("Enter the operator +,-,*,/ : ")
num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter number 2 : "))
calulator(operator,num1,num2)

