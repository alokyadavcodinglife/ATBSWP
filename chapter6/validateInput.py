while True:
    print(f'What is your age?')
    age = input()
    if age.isdecimal:
        break
    print(f'Please enter a number for your age')

while True:
    print(f'Please Create A password')
    password = input()
    if password.isalnum:
        break
    print(r'Please enter only numbers and letter in your password')