import random as random

def main():
    words :tuple = (
    "apple", "river", "mountain", "cloud", "pencil",
    "ocean", "tiger", "window", "garden", "rocket",
    "banana", "forest", "castle", "diamond", "butterfly",
    "thunder", "pillow", "sunset", "guitar", "mirror",
    "elephant", "candle", "rainbow", "puzzle", "island",
    "coffee", "dragon", "bicycle", "planet", "blanket",
    "volcano", "shadow", "cookie", "anchor", "meadow",
    "lantern", "whisper", "jungle", "marble", "compass",
    "penguin", "harbor", "crystal", "feather", "bridge",
    "sunflower", "keyboard", "waterfall", "helmet", "parrot",
    "treasure", "ladder", "snowflake", "pyramid", "turtle",
    "sandwich", "lightning", "backpack", "desert", "violin",
    "strawberry", "chimney", "dolphin", "basket", "galaxy",
    "hammer", "orchard", "seashell", "tornado", "butter",
    "coconut", "firefly", "notebook", "glacier", "squirrel",
    "pancake", "raincoat", "stadium", "cactus", "whistle",
    "footprint", "diamond", "submarine", "meadow", "trumpet",
    "avocado", "snowman", "library", "parachute", "octopus",
    "cinnamon", "spaceship", "watermelon", "backyard", "ribbon",
    "copper", "horizon", "jellyfish", "suitcase", "pineapple",
    "fountain", "telescope", "mushroom", "seagull", "fireplace",
    "lemon", "pocket", "windmill", "igloo", "sapphire",
    "crocodile", "drum", "footbridge", "pumpkin", "envelope",
    "caterpillar", "stadium", "platinum", "rainstorm", "breeze",
    "cheetah", "carousel", "spaghetti", "compass", "dandelion",
    "cobblestone", "marshmallow", "waterfall", "treetop", "penguin",
    "blueberry", "firework", "staircase", "pinecone", "giraffe",
    "sandcastle", "snowboard", "chocolate", "moonlight", "cucumber",
    "teapot", "hammock", "seahorse", "windshield", "magnet",
    "firecracker", "cabin", "sunshine", "keyboard", "peacock",
    "iceberg", "necklace", "toothbrush", "bamboo", "starfish",
    "rainforest", "scooter", "blueprint", "honeybee", "footstep",
    "popsicle", "aquarium", "suitcase", "frost", "volleyball",
    "doorknob", "pineapple", "cobweb", "starlight", "lobster",
    "watercolor", "badger", "trampoline", "sundial", "cereal",
    "helicopter", "jigsaw", "firewood", "semaphore", "pigeon",
    "quicksand", "trophy", "snowstorm", "grapefruit", "pocketwatch",
    "windbreaker", "crayon", "salamander", "campsite", "headphones",
    "skyscraper", "raspberry", "moonstone", "teardrop", "marigold"
)

    word_to_guess :str = random.choice(words)

    hangman_state :int = 0

    answer_string :list[str] = ["_"] * len(word_to_guess)
    
    is_runing :bool = True
    
    while is_runing:
        
        print("*******************************")
        display_hangman(hangman_state)
        
        print()
        print(display_answer_hint(answer_string))
        print("*******************************")

        print()
        guess:str = input("Enter a letter to guess: ").lower()
        print()

        if guess.isdigit():
            print("You can only enter letters. \n")
            continue
        elif len(guess) > 1:
            print("You can only enter one letter at a time. \n")
            continue
        
        if guess in word_to_guess and guess not in answer_string and guess not in ["", " "]:
            print(f"You are right {guess} is in the word to guess. \n")
            for i in range(len(word_to_guess)):
                 if word_to_guess[i] == guess:
                    answer_string[i] = guess
        else:
            hangman_state += 1
            print(f"You are not right {guess} is not in the word to guess. \n")

        if "_" not in answer_string:
             print("******************************* \n")
             print("You win!!.")
             print(f"The word was {" ".join(word_to_guess).capitalize()}")
             is_runing = False
             print()
             print("*******************************")
        elif hangman_state >= 5:
            print("******************************* \n")
            print("You lost.")
            print(f"The word was {" ".join(word_to_guess).capitalize()}")
            is_runing = False
            print()
            print("*******************************")
            
def display_hangman(man:int) -> tuple[str]:
    hangman_art :dict = {
        0 : (""),

        1 : ("o"),

        2 : ("o"
             "|"),
        3 : (" o", 
             "/|\\"),
        4 : (" o" ,
             "/|\\",
             "/"),
        5:   (" o" ,
              "/|\\",
              "/ \\")
            
        
    }


    for line in hangman_art[man]:
            print(line)

def display_answer_hint(hint:list[str]) -> str:
    hint_string :str = " ".join(hint).capitalize()

    return hint_string

if __name__ == "__main__":
    main()