table = {
    'name': ['Darrow', 'Vin', 'Kelsier', 'Evnis'],
    'race':['Red', 'Mistborn','Misting','Revenger'],
    'job' :['Leader', 'Vigilantie', 'Gang Leader', 'King'],
    'gender' :['Male','Female','Male','Unknown']
}

def printTable(table, width):
    print('Here is your table'.center((len(table)+ 1) * width) )
    for x in table.keys():
        print(f'{x}:'.ljust(width) ,end='')
        for y in range(len(table)):
            print( table[x][y].center(width) + ' ', end= '' )
        print('')

def getW(table):
    length = []

    for x in table.keys():
        for y in range(len(table)):
            length.append(len(table[x][y]))
    
    return max(length) + 1



printTable(table, getW(table))