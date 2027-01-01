product_name = input("enter the name of your product :  ")
price = float(input("enter price of your product : "))
quantity = int(input("enter the quantity of your product = "))
discount = float(input("enter your discount =% "))

total = price*quantity
print(f"Total bill : {total}")
final_price = total*discount/100
print(f"Your discount price : {final_price}")
print(f"Your final bill after discount = {total-final_price}")
