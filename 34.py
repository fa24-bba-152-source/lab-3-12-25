items = {"Milk": 2, "Bread": 0, "Eggs": 12, "Juice": 0, "Rice": 5}

names = list(items.keys())
i = 0

while i < len(names):
    if items[names[i]] == 0:
        print(names[i])
    i += 1
