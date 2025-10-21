heart = [
    [".", "0", "0", ".", ".", "."],
    ["0", "0", "0", "0", ".", "."],
    ["0", "0", "0", "0", "0", "."],
    [".", "0", "0", "0", "0", "."],
    [".", "0", "0", "0", "0", "0"],
    [".", "0", "0", "0", "0", "."],
    ["0", "0", "0", "0", "0", "."],
    ["0", "0", "0", "0", ".", "."],
    [".", "0", "0", ".", ".", "."],
]

height = len(heart)      # 8
width = len(heart[0])    # 6

for x in range(width):
    for y in range(height):
        print(heart[y][x], end="")  # print chars on same line
    print()  # newline after each row

print("love you!")
