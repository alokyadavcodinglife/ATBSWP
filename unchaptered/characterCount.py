import pprint
print("Please enter a message to see the count of each character.")
message = input()
count = {}

for character in message:
    count.setdefault(character, 0)
    count[character] += 1

pprint.pprint(count)
