temps = {"Lahore": 35, "Karachi": 30, "Islamabad": 28, "Multan": 40, "Peshawar": 32}

cities = list(temps.keys())
i = 0

while i < len(cities):
    if temps[cities[i]] > 30:
        print(cities[i])
    i += 1
