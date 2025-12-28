import re

KEYWORDS = {"int", "if"}
symbol_table = {}
tokens = []

source_code = """
int a;
int b;
a = 10;
b = a + 5;
"""

token_specification = [
    ("NUMBER", r"\d+"),
    ("ID", r"[a-zA-Z_]\w*"),
    ("OPERATOR", r"[+\-*/=]"),
    ("SYMBOL", r"[;()]"),
    ("SKIP", r"[ \t\n]+"),
    ("MISMATCH", r"."),
]

tok_regex = "|".join("(?P<%s>%s)" % pair for pair in token_specification)

for match in re.finditer(tok_regex, source_code):
    kind = match.lastgroup
    value = match.group()

    if kind == "NUMBER":
        tokens.append(("NUMBER", value))
    elif kind == "ID":
        if value in KEYWORDS:
            tokens.append(("KEYWORD", value))
        else:
            tokens.append(("IDENTIFIER", value))
            if value not in symbol_table:
                symbol_table[value] = {"type": None, "value": None}
    elif kind == "OPERATOR":
        tokens.append(("OPERATOR", value))
    elif kind == "SYMBOL":
        tokens.append(("SYMBOL", value))
    elif kind == "SKIP":
        continue
    else:
        raise RuntimeError("Invalid character")

print("TOKENS:")
for t in tokens:
    print(t)

print("\nSYMBOL TABLE:")
for k, v in symbol_table.items():
    print(k, v)
