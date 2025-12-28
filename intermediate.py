temp_count = 0

def new_temp():
    global temp_count
    temp_count += 1
    return f"t{temp_count}"

# Expression: b = a + 5
t1 = new_temp()
print(f"{t1} = a + 5")
print(f"b = {t1}")
