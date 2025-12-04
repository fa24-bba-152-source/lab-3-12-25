marks = {"Ali": 55, "Sara": 72, "Raza": 40, "Hamza": 90, "Omar": 58}

names = list(marks.keys())
i = 0
while i < len(names):
    if marks[names[i]] < 60:
        print(names[i])
    i += 1
