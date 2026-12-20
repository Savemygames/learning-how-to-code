
def calculate(equivalence:str) -> list[float | int]:
    equation = find_equation(equivalence)
    #these loop goes through a reversed verison of find_items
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
   return operators[op](a , b) #Op the operation you want yo use. a And b the numbers your using. Then returns the answer

def find_equation(equation :str)  -> list[str , int | float]:
    character_list :list = []
    symbols :list = ["**" , "*" , "/" , "+" , "-"]
    for item in equation.split(" "):
        if item.find(".") == -1 and item not in symbols:
                character_list.append(int(item))
        elif item.find(".") > -1 and item not in symbols:
                character_list.append(float(item))
        elif item in symbols:
                character_list.append(item)
        else:
             return None

    return character_list

#video that helped me with lambda. : https://www.youtube.com/watch?v=IljPHDyBRog : helped with calculator logic  https://www.youtube.com/watch?v=mIdUdcHDHrA



print(calculate("2 ** 2 - -1"))