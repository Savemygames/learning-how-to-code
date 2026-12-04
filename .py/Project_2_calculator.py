
def add() -> float | int | None:
    num1 = input("Enter the first number: ")
    num2 = input("Enter the second number: ")
    if num1.find(".") != -1 and num2.find(".") != -1:
        try:
             return float(num1) + float(num2)
        except ValueError:
            return None
    elif not num1.find(".") != -1 and not num2.find(".") != -1:
        try:
            return int(num1) + int(num2)
        except ValueError:
            return None
    if num1.find(".") != -1 and not num2.find(".") != -1:
            try:
                return float(num1) + int(num2)
            except ValueError:
                return None
    else:
        try:
            return int(num1) + float(num2)
        except ValueError:
            return None

for num in range(100):
    print(num)