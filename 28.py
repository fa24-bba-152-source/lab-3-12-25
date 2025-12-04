employees = {"Ali": 45, "Sara": 38, "Raza": 50, "Omar": 29, "Nadia": 42}

keys_list = list(employees.keys())
i = 0
count = 0

while i < len(keys_list):
    if employees[keys_list[i]] > 40:
        count += 1
    i += 1

print(count)
