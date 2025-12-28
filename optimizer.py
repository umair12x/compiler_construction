code = [
    "a = 5",
    "a = 10",
    "b = a"
]

optimized = []
used = set()

for line in reversed(code):
    lhs = line.split("=")[0].strip()
    if lhs not in used:
        used.add(lhs)
        optimized.append(line)

optimized.reverse()

print("Optimized Code:")
for line in optimized:
    print(line)
