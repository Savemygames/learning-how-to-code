import random as random

def main():

    words :tuple = ("water" , "fire" , "wind" , 'earth')

    is_runing :bool = True

    answer :list[str] = []

    word_to_guess :str = random.choice(words)

    while is_runing:
        
        guess :str = input("Enter a letter to guess: ").lower()

        if len(guess) > 1:
            print("You can only enter one letter at a time. ")
            continue
        elif guess.isdigit():
            print("You can only enter letters. ")
            continue

if __name__ == "__main__":
    main()