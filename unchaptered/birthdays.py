birthdays = {"Alok" : "Jun 10", 'Yooni' : 'Jan 17'}

while True:
    print("Enter a name: (blank to quit)")
    name = input()
    if name == '':
        break
    if name in birthdays:
        print(birthdays[name] + ' is the birthday of ' + name)
    else:
        print("I do not know " + name + "'s birthday, please enter a date to be added to the database")
        bday = input()
        birthdays[name] = bday
        print("Database updated")