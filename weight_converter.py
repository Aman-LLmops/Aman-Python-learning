def weight_converter(weight,unit):
    if unit == "K":
        weight = weight*2.205
        unit = "lbs"
        print(f"Your weight are in kilogram {round(weight,1)}{unit}")
    elif unit == "P":
        weight = weight/2.205
        unit = "kgs"
        print(f"Your weight are in pounds {round(weight,1)}{unit}")
    else:
        print(f"{unit},it is invaild")

weight = int(input("Enter your weight = "))
unit = input("Kilogram or Pounds ? K/P = ")
weight_converter(weight,unit)
