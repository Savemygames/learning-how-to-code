
items :dict = {"Apple" : 2.2,
               "Pear" : 3.9,
               "Orange" : 6.58,
               "Water" : 1.99,
               "Sword" : 10.99,
               "knife ": 8.2,
               "Bow" : 9.99 }

money :float = float(input("Enter money to use. "))

cart :str = input("Enter fruits you can buy (Apple , Pear , Orange , Water , Sword the , knife , and a Bow): ").capitalize()

items_to_buy :list[float] = []

total_money :float = 0.0

for wanted_item in cart.split(" "):

    if wanted_item not in items:
        print("That fruit is not in fruits. ")
        continue

    items_to_buy.append(items[wanted_item])

total_money = sum(items_to_buy)

change = round(money - total_money, 1)

if len(items_to_buy) == 0:
     print(f"No items have bin bought your total money is ${money}. ")
elif change < 0.0:
    print(f"You need ${round(change + total_money , 1)}.")
elif money - total_money >= 0.0 and len(items_to_buy) > 0.0:
     print(f"You have bought {cart.split(" ")} your new money total is {round(money - total_money , 1)}")

