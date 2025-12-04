users = {"user1": "pass123", "user2": "longpassword12", "user3": "abcd1234", "user4": "mypassword123"}

names = list(users.keys())
i = 0

while i < len(names):
    if len(users[names[i]]) > 8:
        print(names[i])
    i += 1
