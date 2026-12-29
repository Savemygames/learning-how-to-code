import random as random

is_running :bool = True

highest_number :int = 100

lowest_number:int = 50

incorrent_answers :int = 0

corrent_answers :int = 0

guesses :int = 0

shotcuts :list[str] = ["Give_correct_answer." , "Give_incorrect_answer.", "Close." , "Skip."]
while is_running:

    random_number_range = random.randint(lowest_number , highest_number)

    print()

    guess :str = input(f"Enter a number betwwen {lowest_number} and {highest_number}: ")

    if guess.isdigit():
        guess = int(guess)

        if guess < lowest_number or guess > highest_number:
            print()
            print("That number is out of range. ")
            continue

    elif guess.isdigit() == False and guess not in shotcuts:
        print()
        print("Invaild number")
        continue

    elif guess in shotcuts[0]:
        corrent_answers += 1
        guesses += 1
        print()
        print(f"Your guess was correct. Your guess was {random_number_range}. You have {incorrent_answers} incorrent_answers. And {corrent_answers} corrent_answers")
        
    elif guess in shotcuts[1]:
        guesses += 1
        incorrent_answers += 1
        print()
        print(f"Incorrent the corrent answer was {random_number_range}. You have {incorrent_answers} incorrent_answers. And {corrent_answers} corrent_answers. ")

    elif guess in shotcuts[2]:
        print()
        print("Closing.. program. ")
        is_running = False

    elif guess in shotcuts[3]:
        print()
        print("Skipped question. ")
        continue

    if guess == random_number_range and guess not in shotcuts:
        corrent_answers += 1
        guesses += 1
        print()
        print(f"Your guess was correct. Your guess was {guess}. You have {incorrent_answers} incorrent_answers. And {corrent_answers} corrent_answers. ")
    elif guess != random_number_range and guess not in shotcuts:
        guesses += 1
        incorrent_answers += 1
        print()
        print(f"Incorrent the corrent answer was {random_number_range}. You have {incorrent_answers} incorrent_answers. And {corrent_answers} corrent_answers. ")
        continue


