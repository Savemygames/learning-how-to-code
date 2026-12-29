import random as random

is_runing :bool = True

options :tuple = ("Rock" , "Paper" , "Scissors")

shotcuts :tuple = ("Close" , "Skip")

player_score :int = 0

enemy_score :int = 0

while is_runing:


    enemy_choice :int = random.choice(options)

    print()
    player_choice :str = input("To play Enter Rock , Paper , or Scissors: ").capitalize()

    
    if player_choice not in options and player_choice not in shotcuts:
        print()
        print("Pick Rock , Paper or Scissors. ")

    elif player_choice == enemy_choice or enemy_choice == player_choice:
        print()
        print("It's a tie. Go again. ")
        continue

    elif player_choice in shotcuts[0]:
        print("Closing.. program. ")
        is_runing = False

    elif player_choice in shotcuts[1]:
        print("Skiped round!.")
        continue

    elif player_choice == "Rock" and enemy_choice == "Scissors":
        player_score += 1
        print()
        print(f"You win. The enemy picked {enemy_choice}. ")
        print()
        print(f"The score is {player_score} - {enemy_score}")
        continue

    elif player_choice == "Paper" and enemy_choice == "Rock":
        player_score += 1
        print()
        print(f"You win. The enemy picked {enemy_choice}. ")
        print()
        print(f"The score is {player_score} - {enemy_score}")
        continue

    elif player_choice == "Scissors" and enemy_choice == "Paper":
        player_score += 1
        print()
        print(f"You win. The enemy picked {enemy_choice}. ")
        print()
        print(f"The score is {player_score} - {enemy_score}")
        continue
    else:
        enemy_score += 1
        print()
        print(f"You lose. The enemy picked {enemy_choice}. ")
        print()
        print(f"The score is {player_score} - {enemy_score}")
        continue
