while True:

    items :dict = {
        "Apple" : 2.2,
        "Pear" : 3.9,
        "Orange" : 6.58,
        "Water" : 1.99,
        "Sword" : 10.99,
        "Bow" : 9.99 }

    print(" ")

    try:
        money :float  = float(input("Enter a amount of money to use: $"))
    except ValueError:
        print("invaild number")
        continue
    
    print(" ")
    cart :list[str] = input(f"Enter the items you want to buy. Available items are ({items}): ").split(" ")

    if any(x.capitalize() in ["Leave" , "Quit" , "Close"] for x in cart):
        print(" ")
        print("Closing.. program.")
        break

    elif any((x.capitalize()) in ["Get_all" , "Buy_all" , "Buy_everything"] for x in cart ):
        print(" ")
        print(f"You have bought an {list[str](items.keys())} current balance is ${money}. ")

        continue

    wanted_item_values :list[float] = []

    wanted_item_keys :list[str] = []

    print(" ")
    print("Removing duplicates from cart")

    cart = list[str](dict.fromkeys(cart))

    for wanted_item in cart:
        try:
            wanted_item_keys.append(wanted_item)
            wanted_item_values.append(items[wanted_item.capitalize()])
        except KeyError:
            print(f"Removing {wanted_item} from final answer. ")
            wanted_item_keys.remove(wanted_item)
            continue

    wanted_item_keys = [item_name.capitalize() for item_name in wanted_item_keys]
    
    total_cost :float = round(sum(wanted_item_values) , 2)

    change :float = round(money - total_cost , 2)

    if len(wanted_item_values) == 0:
        print(" ")
        print("No items have been bought. ")
    elif change >= 0:
        print(" ")
        print(f"You have bought an {wanted_item_keys}. Your current balance is ${change}. The total cost is ${total_cost}. ")
    elif change < 0:
        print(" ")
        print(f"You need ${round(total_cost - money , 2)} more to buy {wanted_item_keys}.")

    print(" ")

    choice :str = input("Do you want to keep playing or close the program. To keep playing type play or press enter. To stop playing type close.").capitalize()

    if choice in ["Yes i want to keep playing." , "Yes keep playing." , "Yes keep playing."] or choice == "":
        print("Restarting.. program. ")
        continue

    elif choice in ["No i want to close the program." , "No i want to leave the program." , "No please close the program."]:
        print("Closing.. program. ")
        break