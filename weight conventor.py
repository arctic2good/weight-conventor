weight = float(input("Enter your weight: "))
unit = input("Kilograms (kg) or pounds (lb) (K or L): ")
if unit == "K":
    weight = weight * 2.205
    unit = "pounds"
    print(f"Your weight is {round(weight, 1)} {unit}")
elif unit == "L":
    weight = weight / 2.205
    unit = "kilograms"
    print(f"Your weight is {round(weight, 1)} {unit}")
else:
    print(f"{unit} was not valid")
