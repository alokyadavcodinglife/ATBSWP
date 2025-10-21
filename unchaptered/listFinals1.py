import copy

enemies = []

while True:
    enemy = input("Who is your enemy? (type 'exit' to stop): ")
    if enemy.lower() == "exit":
        break
    enemies.append(enemy)

enemies.sort()

if len(enemies) > 1:

    gaymer = copy.deepcopy(enemies) 
    enemies.append(gaymer)

    enemies = enemies[:-1] + ["and"] + [enemies[-1]]



if len(enemies) == 0:
    print("")
else:   
    print(enemies)
