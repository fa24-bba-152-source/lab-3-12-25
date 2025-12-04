movies = {"Movie1": 2005, "Movie2": 2012, "Movie3": 1999, "Movie4": 2008, "Movie5": 2015}

names = list(movies.keys())
i = 0

while i < len(names):
    if movies[names[i]] < 2010:
        print(names[i])
    i += 1
