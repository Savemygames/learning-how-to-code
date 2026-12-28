
while True:
    
    items :dict = {"Apple" : 2.2,
                   "Pear" : 3.9,
                   "Orange" : 6.58,
                    "Water" : 1.99,
                    "Sword" : 10.99,
                     "Bow" : 9.99 }

    print(" ")
    money :float  = float(input("Enter a amount of money to use: $"))

    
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

    cart = list[str](dict.fromkeys(cart))

    for wanted_item in cart:
        try:
            wanted_item_keys.append(wanted_item)
            wanted_item_values.append(items[wanted_item.capitalize()])
        except KeyError:
            print(f"{wanted_item} is not in items.")
            wanted_item_keys.remove(wanted_item)
            continue
        
    total_cost :float = round(sum(wanted_item_values) , 2)

    change :float = round(money - total_cost , 2)

    if len(wanted_item_values) == 0:
        print(" ")
        print("No items have been bought. ")
    elif change >= 0:
        print(" ")
        print(f"You have bought a {wanted_item_keys}. Your current balance is ${change}. The total cost is {total_cost}")
    elif change < 0:
        print(" ")
        print(f"You need ${round(total_cost - money , 2)} more to buy {wanted_item_keys}. ")
