import re

intermediate_code = [
    "t1 = 2 + 3",
    "t2 = t1 * 4",
    "a = t2"
]

print("Before Optimization:")
for line in intermediate_code:
    print(line)

optimized_code = []

for line in intermediate_code:
    match = re.match(r"(\w+)\s*=\s*(\d+)\s*([\+\-\*/])\s*(\d+)", line)

    if match:
        result, op1, operator, op2 = match.groups()
        op1, op2 = int(op1), int(op2)

        if operator == "+":
            value = op1 + op2
        elif operator == "-":
            value = op1 - op2
        elif operator == "*":
            value = op1 * op2
        elif operator == "/":
            value = op1 // op2

        optimized_code.append(f"{result} = {value}")
    else:
        optimized_code.append(line)

print("\nAfter Constant Folding:")
for line in optimized_code:
    print(line)
