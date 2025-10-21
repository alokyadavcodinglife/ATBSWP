import time
list = [0, 1]

iterations = int(input("How many iterations would you like? Please enter a number:"))

print(list[-2])
print(list[-1])
for i in range(0, iterations - 2):
    y = list[-2] + list[-1]
    list.append(y)
    print(y, flush=True)
    time.sleep(0.01)


        
