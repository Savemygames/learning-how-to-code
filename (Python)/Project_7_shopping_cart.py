
while True:
    
    items :dict = {"Apple" : 2.2,
                   "Pear" : 3.9,
                   "Orange" : 6.58,
                    "Water" : 1.99,
                    "Sword" : 10.99,
                     "Bow" : 9.99 }

    print(" ")
    money :float  = float(input("Enter a amount of money to use: "))

    
    print(" ")
    cart :list[str] = input(f"Enter the items you want to buy. Available items are ({items}): ").split(" ")

    if any(x.capitalize() in ["Leave" , "Quit" , "Close"] for x in cart):
        print(" ")
        print("You have closed the program.")
        break

    elif any(x.capitalize() in ["All" , "Buy_all" , "Buy_everything"] for x in cart):
        print(" ")
        print(f"You have bought {list[str](items.keys())} current balance is ${money}. ")

        continue

    wanted_item_values :list[float] = []

    wanted_item_keys :list[str] = []

    for wanted_item in cart:
        if any(cart.count(name) <= 1 for name in cart ):
             Uppcase :str = wanted_item.capitalize()
             wanted_item_values.append(items[Uppcase])
             wanted_item_keys.append(Uppcase)  
        else:
            print(" ")
            print(f"You have can only one {wanted_item} when shopping. ")
            continue
    
    total :float = round(sum(wanted_item_values) , 2)

    change :float = round(money - total , 2)

    if len(wanted_item_values) == 0:
        print(" ")
        print("No items have been bought. ")
    elif change >= 0:
        print(" ")
        print(f"You have bought {wanted_item_keys} items your current balance is ${change}. ")
    elif change < 0:
        print(" ")
        print(f"You need ${round(total - money , 2)} more to buy {wanted_item_keys}. ")
