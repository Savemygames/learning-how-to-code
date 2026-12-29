import random as random

#● ┌ ─ ┐ │ └ ┘

is_ruuning :bool = True

dice_art :dict = {
    1 : (  "┌─────────┐",
           "|         |",
           "|    ●    |",
           "|         |",
           "└─────────┘"),
    2 : (  "┌─────────┐",
           "| ●       |",
           "|         |",
           "|       ● |",
           "└─────────┘"),
    3 : (  "┌─────────┐",
           "| ●       |",
           "|    ●    |",
           "|       ● |",
           "└─────────┘"),
    4 : (  "┌─────────┐",
           "| ●     ● |",
           "|         |",
           "| ●     ● |",
           "└─────────┘"),
    5 : (  "┌─────────┐",
           "| ●     ● |",
           "|    ●    |",
           "| ●     ● |",
           "└─────────┘"),
    6 : (  "┌─────────┐",
           "| ●     ● |",
           "| ●     ● |",
           "| ●     ● |",
           "└─────────┘"),
}


while is_ruuning:
    total :int = 0

    dice_values :list[int] = []

    print()
    number_of_dice :str = input("Enter a number of dice to roll: ")

    if number_of_dice.isdigit():
        number_of_dice = int(number_of_dice)
    else:
        print("Enter a whole number")
        continue

    for dice in range(number_of_dice):
        dice_values.append(random.randint(1 , 6))

    for value in dice_values:
        for line in dice_art.get(value):
            print(line)


    total = sum(dice_values)

    print()
    print(f"The total is {total}")

    print()
    player_option :str = input("Roll again? type play or press enter to roll again. To stop type close. ").capitalize()

    if player_option in ["Play" , " " , ""]:
        print()
        print("Restarting... program.")
        continue
    elif player_option in ["Close"]:
        print("Closing.. program.")
        print()
        is_ruuning = False