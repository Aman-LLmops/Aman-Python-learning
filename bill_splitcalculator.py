#bill split calcultaor
food = int(input("enter your food spends = "))
rent = int(input("enter your room/flat rent = "))
electricity_bills = int(input("enter your electricity bill = "))
charge_perunit = int(input("enter your charge per unit of room/flat = "))
person = int(input("enter the no of person living in the room/flat = "))

total_bill = (electricity_bills * charge_perunit)

output = (food + rent + total_bill)// person
print(f"the payable amount of each person are : {output}")

