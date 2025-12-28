symbol_table = {}

def declare(var):
    if var in symbol_table:
        print(f"Semantic Error: Multiple declaration of {var}")
    else:
        symbol_table[var] = "int"

def use(var):
    if var not in symbol_table:
        print(f"Semantic Error: Undeclared variable {var}")

declare("a")
declare("b")
use("a")
use("c")  

print("Symbol Table:", symbol_table)
