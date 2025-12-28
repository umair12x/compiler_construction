tokens = [
    ("KEYWORD", "int"), ("IDENTIFIER", "a"), ("SYMBOL", ";"),
    ("KEYWORD", "int"), ("IDENTIFIER", "b"), ("SYMBOL", ";"),
    ("IDENTIFIER", "a"), ("OPERATOR", "="), ("NUMBER", "10"), ("SYMBOL", ";")
]

i = 0

def match(expected):
    global i
    if tokens[i][1] == expected:
        i += 1
    else:
        raise Exception(f"Syntax Error: expected {expected}")

def declaration():
    global i
    match("int")        
    i += 1              
    match(";")        

def assignment():
    global i
    i += 1            
    match("=")
    i += 1             
    match(";")

while i < len(tokens):
    if tokens[i][1] == "int":
        declaration()
    else:
        assignment()

print("SYNTAX ANALYSIS COMPLETED SUCCESSFUL")
