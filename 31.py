animals = {"Dog": 12, "Cat": 15, "Rabbit": 9, "Turtle": 80, "Hamster": 3}

keys_list = list(animals.keys())
i = 0
min_animal = keys_list[0]

while i < len(keys_list):
    if animals[keys_list[i]] < animals[min_animal]:
        min_animal = keys_list[i]
    i += 1

print(min_animal)
