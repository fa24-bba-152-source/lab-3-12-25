scores = {"Ali": 50, "Sara": 80, "Omar": 40, "Raza": 95, "Nadia": 88}

max_player = "Ali"

for p in scores:
    if scores[p] > scores[max_player]:
        max_player = p

print(max_player)
