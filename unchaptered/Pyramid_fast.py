columns = int(input("Enter the number of columns: "))
width = 2
indents = int(columns)

while width <= columns + 1:
    for _ in range(indents):
        print(' ', end='')
    for _ in range(width):
        print('#', end='')
    print()
    indents -= 1
    width += 1
    
