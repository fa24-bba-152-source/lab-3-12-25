pop = {"Pakistan": 240, "Nepal": 30, "India": 1400, "Sri Lanka": 22, "China": 1400}

count = 0
for c in pop:
    if pop[c] > 50:
        count += 1

print(count)
