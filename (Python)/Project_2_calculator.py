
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

print(find_numbers("19999 2"))