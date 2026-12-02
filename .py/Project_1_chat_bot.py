import os

bot_name : str = "ChatBot"

print(f"Hello, I am {bot_name} my purpose is to help you with any questions.")
while True:
    user_input : str = input(f"You: ").lower()
    if user_input in ["hi", "hello"]:
        print("Hello, how are you?.")
    elif user_input in ["bye", "see you", "goodbye"]:
        print("Goodbye Have a great day.!")
        break
    elif user_input in ["clean", "clear", "clean up"]:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"{bot_name}: Cleaning up...")
        print(f"{bot_name}: Cleaned up...")
    elif user_input in ["say"]:
        print(f"{bot_name}: Sure! Please provide a message to say.")
        message = str(input("Message: "))
        print(f"{bot_name}: {message}")
    elif user_input in ["add" , "+"]:
        print(f"{bot_name}: Sure! Please provide two numbers to add.")
        try:
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))
            print(f"{bot_name}: Adding {num1} and {num2} equals {num1 + num2}.")
        except ValueError as e:
            print("Error:", e , "solution: " ,"change the string to an integer or float to be able to add.")
    elif user_input in ["subtract" , "-"]:
        print(f"{bot_name}: Sure! Please provide two numbers to subtract.")
        try:
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))
            print(f"{bot_name}: Subtracting {num2} from {num1} equals {num1 - num2}.")
        except ValueError as e:
            print("Error:", e , "solution: " ,"change the string to an integer or float to be able to subtract.")
    else:
            print(f"{bot_name}: I'm sorry, I didn't understand that. Please try again.")


#video link: https://www.youtube.com/watch?v=