
def calculate(equivalence:str , step :int = 0 , index :int = 0) -> int | float:
   equation = find_equation(equivalence)
   while index < len(equation):
      if equation[index] =="**" and equation.count("**") > 0:
          result = operation(equation[index - 1 ] , equation[index + 1] , equation[index])
          equation[index - 1 : index + 2] = [result]
          step = 1
      elif equation[index] =="*" and equation.count("*") > 0 and step == 1:
          result = operation(equation[index - 1 ] , equation[index + 1] , equation[index])
          equation[index - 1 : index + 2] = [result]
          step = 2
      elif equation[index] == "/" and equation.count("/") > 0 and step == 2:
          result = operation(equation[index - 1 ] , equation[index + 1] , equation[index])
          equation[index - 1 : index + 2] = [result]
          step = 3
      elif equation[index] == "+" and equation.count("+") > 0 and step == 3:
          result = operation(equation[index - 1 ] , equation[index + 1] , equation[index])
          equation[index - 1 : index + 2] = [result]
          step = 4
      elif equation[index] == "-" and equation.count("-") > 0 and step == 4:
          result = operation(equation[index - 1 ] , equation[index + 1] , equation[index])
          equation[index - 1 : index + 2] = [result]
          step = 0
      else:
          index += 1
   return equation


   
def operation(a:int | float , b:int | float , op:str ) -> int | float:
   operators:dict = {
      "**" : lambda x,y :x**y,
      "*"  : lambda x,y :x*y,
      "/"  : lambda x,y :x/y,
      "+"  : lambda x,y :x+y,
      "-"  : lambda x,y :x-y
   }
   return operators[op](a , b)

def find_equation(equation :str)  -> list:
    character_list :list = []
    #This loop goes thought the list made by the split function. Item is the object that the loop is currently on.
    for item in equation.split(" "):
         #The split function makes a list of words separated by spaces.
         if item.isdigit():
            character_list.append(int(item))
         elif item.find(".") > -1:
            character_list.append(float(item))
         elif item in ["+" , "-" , "*" , "/"  , "**" , "(" , ")"]:
             character_list.append(item)
         else:
             return []

    return character_list 

print(calculate("10 ** 2 ** 2 * 2 / 5 + 1 - 10") ,10 ** 2 ** 2 * 2 / 5 + 1 - 10)

#videos that helped me with lambda : https://www.youtube.com/watch?v=IljPHDyBRog : calculator 