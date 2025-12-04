stock = {"Sugar": 5, "Oil": 12, "Rice": 3, "Milk": 20, "Salt": 2}

for item in stock:
    if stock[item] < 10:
        print(item)
