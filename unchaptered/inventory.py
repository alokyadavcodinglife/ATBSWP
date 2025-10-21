
stuff = {"rope": 6, "torch" : 12, "longsword" : 1, 'gold coin' : 42}
dragonLoot = ["gold coin", 'ruby', 'dragon heart', 'gold coin', 'gold coin']
def displayInventory(inventory):
    print("Inventory:")
    count = 0
    for item, value in inventory.items():
        print(str(value) + " "  + item )
        count += value
    print("Total Number of Items: " + str(count))
def addItemsToInventory(items, inventory):
    Count_List = []
    for i in items:
        count = items.count(i)
        Count_List.append(count)
    addDictionary = dict(zip(items, Count_List))
    for key in inventory.keys() | addDictionary.keys():  # union of keys
        inventory[key] = inventory.get(key, 0) + addDictionary.get(key, 0)



displayInventory(stuff)
addItemsToInventory(dragonLoot, stuff)
displayInventory(stuff)