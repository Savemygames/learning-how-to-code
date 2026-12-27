Principal :float = 0.0
Rate :float = 0.0
Time :int = 0

while True:
    while Principal <= 0.0:
        try:
            Principal = float(input("Enter Principal as a decimal number: "))
        except ValueError:
            print("Principal can't be less than zero or equal to zero") 

    while Rate <= 0.0:
        try:
            Rate = float(input("Enter Rate as a decimal number: "))
        except ValueError:
            print("Rate can't be less than zero or equal to zero") 

    while Time <= 0:
        try:
            Time = int(input("Enter a time as a whole number: "))
        except ValueError:
            print("Time can't be less than zero or equal to zero") 


    total = Principal * (1 + Rate / 100 ) ** Time

    print(f"your total is | ${total} in {Time:.2f} year/s: .")

    Principal = 0.0
    Rate = 0.0
    Time = 0