squares = []


for x in range(1,101):
    squares.append(x ** 2)

print(squares)
print(f'{min(squares)} min, {max(squares) ** 1/2} max, {sum(squares)} sum')