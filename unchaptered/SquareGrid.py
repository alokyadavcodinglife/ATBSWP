import time, sys

print('Please enter the side length of your grid')
grid_size = int(input())
b_count = 0
r_count = 0
# Check if the grid size is odd
if (grid_size % 2) == 1:
    for x in range(grid_size):  # Loop for each row
        for y in range(grid_size):  # Loop for each column
            if (x + y) % 2 == 0:
                print('x ', end='')
                b_count += 1
            else:
                print('o ', end='')
                r_count += 1
        print()  # New line after each row
else:
  for x in range(grid_size):  # Loop for each row
        for y in range(grid_size):  # Loop for each column
            if (x + y) % 2 == 0:
                print('x ', end='')
                b_count += 1 # count
            else:
                print('o ', end='')
                r_count += 1 # count
        print()
time.sleep(1) #printing the count 
print(b_count + r_count, end='')
print(' total squares ', end='')
print(str(b_count) + ' Xs, and ', end='' )
print(str(r_count) + ' Os, ')