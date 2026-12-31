def temprature_converter(temprature,unit):
    if unit == "C":
        temprature = temprature*9/5+32
        print(f"Your temprature in F = {round(temprature,1)}℉")
    elif unit == "F":
        temprature = temprature - 32*9/5
        print(f"Your termprature in C = {round(temprature,1)}°C")
    else:
        print(f"{unit}, invalid unit")

temprature = float(input("Enter your temprature = "))
unit = input("Celsius or Farhanite C/F : ")
temprature_converter(temprature,unit)
