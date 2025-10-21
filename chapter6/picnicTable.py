def printPicnic(items, leftWidth, rightWidth):
    print('Picnic Items'.center(leftWidth+ 3*rightWidth, '-'))
    total = 0
    for v in items.values():
        totalCost = v['cost'] * v['amount']
        print(v['name'].ljust(leftWidth, '.') + str(v['amount']).rjust(rightWidth, ' ')+ (str(v['cost'])+ '$').rjust(rightWidth, ' ') + (str(totalCost) + '$').rjust(rightWidth, ' '))
        total += totalCost
    print(f'Your total cost for the trip was: {total}$'.center(leftWidth+ 3*rightWidth, '-'))
    
        




items = {
    'item1': {'name': 'Apples',     'amount': 12, 'cost': 3.5},
    'item2': {'name': 'Sandwiches', 'amount': 5,  'cost': 10.0},
    'item3': {'name': 'Juice',      'amount': 3,  'cost': 2.0},
    'item4': {'name': 'Chips',      'amount': 4,  'cost': 1.5},
    'item5': {'name': 'Cookies',    'amount': 20, 'cost': 4.0},
    'item6': {'name': 'Soda',       'amount': 6,  'cost': 3.0},
    'item7': {'name': 'Plates',     'amount': 10, 'cost': 2.5},
    'item8': {'name': 'Cups',       'amount': 10, 'cost': 2.0},
    'item9': {'name': 'Napkins',    'amount': 30, 'cost': 1.0}
}


def dictSlice(d, y, x ):
    returnItems = dict(list(d.items())[y:x])
    return returnItems


printPicnic(items, 25, 10)
printPicnic(dictSlice(items, 0, 15), 10, 8)