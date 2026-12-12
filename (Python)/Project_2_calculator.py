
def calculate(equivalence:str) -> float | int:
   equation_list = find_equation(equivalence)
   index :int = 0

   while index < len(equation_list):
       if equation_list[index] in ["(" , ")"]:
          result = equation_list[index + 1] + equation_list[index + 3]

          index += 1
       return equation_list
def find_equation(equation :str)  -> list:
    character_list :list = []

    for item in equation.split(" "):
         if item.isdigit():
            character_list.append(int(item))
         elif item.find(".") > -1:
            character_list.append(float(item))
         elif item in ["+" , "-" , "*" , "/"  , "(" , ")"]:
             character_list.append(item)
         else:
             return []

    return character_list 

print(calculate("( 100 + 10 ) + 1"))