import sys


try:
    if len(sys.argv) < 2:
        print('Usage Error: python caesearCipherBruteForce.py [message] [key]')
        sys.exit()

    message = sys.argv[1]
    key = sys.argv[2]
except:
    while True:
        message = input('What is the message you want to convert? ')
        if message.isascii():
            key = input('Input the given key to continue: ')
            if key.isdecimal():
                key = int(key)
                break
            else:
                print('Please enter only numbers')
        else:
            print('Please enter a message with only letters, numbers, and punctuation.')


Letters = {
    'lowercase': {chr(i + 96): i for i in range(1, 27)},
    'uppercase': {chr(i + 64): i for i in range(1, 27)},
    'digits': {str(i): i+1 for i in range(10)},  # '0' → 1, '1' → 2, ..., '9' → 10
    'punctuation': {
        '!': 1, '"': 2, '#': 3, '$': 4, '%': 5, '&': 6, "'": 7, '(': 8, ')': 9, '*': 10, '+': 11, ',': 12, '-': 13,
        '.': 14, '/': 15, ':': 16, ';': 17, '<': 18, '=': 19, '>': 20, '?': 21, '@': 22, '[': 23, '\\': 24, ']': 25,
        '^': 26, '_': 27, '`': 28, '{': 29, '|': 30, '}': 31, '~': 32, ' ': 33
    }
}

ReverseLetters = {
    'lowercase': {i: chr(i + 96) for i in range(1, 27)},
    'uppercase': {i: chr(i + 64) for i in range(1, 27)},
    'digits': {i+1: str(i) for i in range(10)},  # 1 → '0', 2 → '1', ..., 10 → '9'
    'punctuation': {
        1: '!', 2: '"', 3: '#', 4: '$', 5: '%', 6: '&', 7: "'", 8: '(', 9: ')', 10: '*', 11: '+', 12: ',', 13: '-',
        14: '.', 15: '/', 16: ':', 17: ';', 18: '<', 19: '=', 20: '>', 21: '?', 22: '@', 23: '[', 24: '\\', 25: ']',
        26: '^', 27: '_', 28: '`', 29: '{', 30: '|', 31: '}', 32: '~', 33: ' '
    }
}


# Step 1: Store positions of each char by category
numChar = {
    'numbersLowercase': {},
    'numbersUppercase': {},
    'numbersDigits': {},
    'numbersPunctuation': {}
}

for index, ch in enumerate(message):
    if ch in Letters['lowercase']:
        numChar['numbersLowercase'].setdefault(ch, []).append(index)
    elif ch in Letters['uppercase']:
        numChar['numbersUppercase'].setdefault(ch, []).append(index)
    elif ch in Letters['digits']:
        numChar['numbersDigits'].setdefault(ch, []).append(index)
    elif ch in Letters['punctuation']:
        numChar['numbersPunctuation'].setdefault(ch, []).append(index)

# Step 2: Shift each character's number by key with wrapping
charDigi = {
    'numbersLowercase': [],
    'numbersUppercase': [],
    'numbersDigits': [],
    'numbersPunctuation': []
}
for category in charDigi:
    for char in numChar[category]:
        # Select the matching dictionary in Letters
        if category == 'numbersLowercase':
            source_dict = Letters['lowercase']
        elif category == 'numbersUppercase':
            source_dict = Letters['uppercase']
        elif category == 'numbersDigits':
            source_dict = Letters['digits']
        elif category == 'numbersPunctuation':
            source_dict = Letters['punctuation']
        
        # Shift the value
        newNum = source_dict[char] + int(key)
        if newNum > len(source_dict):
            newNum -= len(source_dict)
        for i in range(len(numChar[category][char])):
            charDigi[category].append(newNum)


# Step 3: Map shifted numbers back to characters
translatedText = {
    'transLowercase': [],
    'transUppercase': [],
    'transDigits': [],
    'transPunctuation': []
}

category_map = {
    'numbersLowercase': 'transLowercase',
    'numbersUppercase': 'transUppercase',
    'numbersDigits': 'transDigits',
    'numbersPunctuation': 'transPunctuation'
}
reverse_category_map = {
    'transLowercase': 'numbersLowercase',
    'transUppercase': 'numbersUppercase',
    'transDigits': 'numbersDigits',
    'transPunctuation': 'numbersPunctuation'
}


for category in category_map:
    for char in charDigi[category]:
        # Select the matching dictionary in Letters
        if category == 'numbersLowercase':
            source_dict = ReverseLetters['lowercase']
        elif category == 'numbersUppercase':
            source_dict = ReverseLetters['uppercase']
        elif category == 'numbersDigits':
            source_dict = ReverseLetters['digits']
        elif category == 'numbersPunctuation':
            source_dict = ReverseLetters['punctuation']
        
        # Shift the value
        newChar = source_dict[char] 
        translatedText[category_map[category]].append(newChar) 

shiftedMessageBroken = [' '] * len(message)

for category in category_map:
    for char in numChar[category]:
        for items in numChar[category][char]:
            shiftedMessageBroken[items] = translatedText[category_map[category]].pop(0)





        





print("\nOriginal message:")
print(message, end='')
print("\nShifted message:")
print(''.join(shiftedMessageBroken))

