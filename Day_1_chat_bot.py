bot_name :str  = "Bot"

print(f"Hello! human I am {bot_name} I am to answer any questions you might have.")

def add(a , b):
    if a == int(a) and b == int(b) or a == float(a) and b == float(b):
        return a + b
    else:
        return "Error: Please provide two numbers to add."

while True:
    user_input = input("you: ")
    if user_input in ["add" , "+"]:
        print(f"{bot_name}: Sure! I can help you with addition. Please provide two numbers to add.")