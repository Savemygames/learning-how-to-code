unit :str = input("Is this temperature is  Celsius or Fahrnheit (C/F/K): ").upper()
temp :float = float(input("Enter your temperature: "))

if unit == "C":
    temp = round((9 *  temp) / 5 + 32 , 1)
    print(f"The temperature in Fahrenheit is : {temp} F")
elif unit == "F":
    temp = round((temp - 32) * 5/9 , 1)
    print(f"The temperature in Celsius is : {temp} C")
elif unit == "K":
    temp = round((temp - 273.15) * 9/ 5 + 32 , 1)
    print(f"The temperature in Kelvin is : {temp} C")
else:
    print(f"{unit} is an invalid unit of measurement")