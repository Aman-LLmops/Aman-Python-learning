#Shopping cart
foods = []
prices =[]
total = 0

while True:
    food = input("Enter your food (q to quit) = ")
    if food.lower() == "q":
        break
    else:
        price = int(input(f"Enter Price of {food} = $  "))
        foods.append(food)
        prices.append(price)
print("-------Your Cart-------")

for food in food:
    print(food,end='')

for price in prices:
    total += price

print("Your total is $",{total})


        
