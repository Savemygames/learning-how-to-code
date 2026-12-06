

# def add() -> float | int | None:
#     num1 :str = input("Enter the first number: ")
#     num2 :str = input("Enter the second number: ")
#     if num1.find(".") != -1 and num2.find(".") != -1:
#         try:
#              return float(num1) + float(num2)
#         except ValueError:
#             return None
#     elif not num1.find(".") != -1 and not num2.find(".") != -1:
#         try:
#             return int(num1) + int(num2)
#         except ValueError:
#             return None
#     if num1.find(".") != -1 and not num2.find(".") != -1:
#             try:
#                 return float(num1) + int(num2)
#             except ValueError:
#                 return None
#     else:
#         try:
#             return int(num1) + float(num2)
#         except ValueError:
#             return None

def find_numbers(text :str):
    Found_words :list[str] = []
    number_list :list[float , int] = []
    
    split = text.split(" ")
    for word in split:
            Found_words.append(word)
    for item in Found_words:
         if item.isdigit():
          number_list.append(int(item))

    return number_list

print(find_numbers("1 2"))