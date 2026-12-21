
def calculate(equivalence:str) -> list[float | int]:
    equation = find_equation(equivalence)
    #These loop goes through a reversed verison of find_items
    for i in reversed(find_items(("**" , ),equation)):
        #Result solves the exponents in equation.
        result = operation(equation[i - 1], equation[i + 1], equation[i])
        equation[i - 1:i + 2] = [result]
        #Puts the values made by result to the right places.
    for i in reversed(find_items(("*" , "/" , "+" , "-"),equation)):
        #In this loop result solves multiplication , division , adding , and subtraction in equation.
        result = operation(equation[i - 1], equation[i + 1], equation[i])
        #Puts the values made by result to the right places.
        equation[i - 1:i + 2] = [result]

    return equation #Returns the final answer.

def find_items(filter:tuple , list_in_use :list) -> list[int]:
    indexs :list[int] = []
    #This loop counts up to the length of list_in_use.
    for i in range(len(list_in_use)):
        #This checks if the item in list_in_use is equal to any symbol in filter.
        if list_in_use[i] in filter:
            #it is the item's index gets added to indexs
            indexs.append(i)
        
    return indexs #Retutns the indexs

def operation(a:int | float , b:int | float , op:str ) -> int | float:
   #The operators that operation can use.
   operators:dict = {
      "**" : lambda x,y :x**y,
      "*"  : lambda x,y :x*y,
      "/"  : lambda x,y :x/y,
      "+"  : lambda x,y :x+y,
      "-"  : lambda x,y :x-y
   }
   return operators[op](a , b) #Op the operation you want you use. a And b the numbers your using. Then returns the answer

def find_equation(equation :str)  -> list[str , int | float]:
    character_list :list = []
    symbols :list = ["**" , "*" , "/" , "+" , "-"]
    #This loop goes through the list made by the split function. The split function splits characters in a string by a something. And then puts the chatacter in a list.
    for item in equation.split(" "):
        #Checks if the string has a decimal point in it.
        if item.find(".") == -1 and item not in symbols:
                #If it does it gets converted to a decimal number.
                character_list.append(int(item))
        #Checks if the string does not have a decimal point in it.
        elif item.find(".") > -1 and item not in symbols:
                #If it does not it gets converted to a whole number.
                character_list.append(float(item))
        #Checks if the item is equal to any item in symbols
        elif item in symbols:
                #If it is the item gets added to character_list
                character_list.append(item)
        #No if other case apply.
        else:
             #Skip this item
             return None 

    return character_list

print(calculate("2 ** 2 ** 10") , 2 ** 2 - -1.2)

#Helped me with lambda. : https://www.youtube.com/watch?v=IljPHDyBRog. 
#Helped with calculator logic  https://www.youtube.com/watch?v=mIdUdcHDHrA.
#Helped me with understanding the reversed function https://www.youtube.com/watch?v=bchi-TI5Uy8.