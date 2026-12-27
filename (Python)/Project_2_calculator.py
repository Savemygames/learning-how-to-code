import datetime

while True:
    operation :str = input("Enter a operation to use ")
    operators:dict = {
      "**" : lambda x,y :x**y,
      "*"  : lambda x,y :x*y,
      "/"  : lambda x,y :x/y,
      "+"  : lambda x,y :x+y,
      "-"  : lambda x,y :x-y
    }
    num1 :str= input("Enter the first number ")
    num2 :str= input("Enter the second number ")

    new_num1:int | float
    new_num2: int | float 
    
    if num1.find(".") > -1:
        try:
            new_num1 = float(num1)
        except:
            break
    elif num1.find(".") == -1:
        try:
            new_num1 = int(num1)
        except:
            break

    if num2.find(".") > -1:
        try:
            new_num2 = float(num2)
        except:
            break
    elif num2.find(".") == -1:
        try:
            new_num2 = int(num2)
        except:
            break

    if operation in ["**", "*" , "/" , "+" , "-"]:
        try:
            print(operators[operation](new_num1 , new_num2) , f" equation {new_num1} {operation} {new_num2}")
        except:
            break