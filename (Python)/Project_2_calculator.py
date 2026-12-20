
def calculate(equivalence:str) -> list[float | int]:
    equation = find_equation(equivalence)
    
    for i in reversed(find_items(("**" , ),equation)):
        result = operation(equation[i - 1], equation[i + 1], equation[i])
        equation[i - 1:i + 2] = [result]
    for i in reversed(find_items(("*" , "/" , "+" , "-"),equation)):
        result = operation(equation[i - 1], equation[i + 1], equation[i])
        equation[i - 1:i + 2] = [result]

    return equation

def find_items(filter:tuple , list_in_use :list) -> list[int]:
    indexs :list[int] = []
    for i in range(len(list_in_use)):
        if list_in_use[i] in filter:
            indexs.append(i)
        
    return indexs 

def operation(a:int | float , b:int | float , op:str ) -> int | float:
   operators:dict = {
      "**" : lambda x,y :x**y,
      "*"  : lambda x,y :x*y,
      "/"  : lambda x,y :x/y,
      "+"  : lambda x,y :x+y,
      "-"  : lambda x,y :x-y
   }
   return operators[op](a , b)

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

#videos that helped me with lambda : https://www.youtube.com/watch?v=IljPHDyBRog : calculator 



print(calculate("2 ** 2 ** 10") , 2 ** 2 + 2 ** 2 + 1 - -1)