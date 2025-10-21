import sys

try:
    if len(sys.argv) < 3:
        raise Exception

    message = sys.argv[1]
    key = int(sys.argv[2])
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

# --- Dictionaries ---
Letters = {
    'lowercase': {chr(i + 96): i for i in range(1, 27)},
    'uppercase': {chr(i + 64): i for i in range(1, 27)},
    'digits': {str(i): i+1 for i in range(10)},
    'punctuation': {
        '!': 1, '"': 2, '#': 3, '$': 4, '%': 5, '&': 6, "'": 7, '(': 8, ')': 9, '*': 10, '+': 11, ',': 12, '-': 13,
        '.': 14, '/': 15, ':': 16, ';': 17, '<': 18, '=': 19, '>': 20, '?': 21, '@': 22, '[': 23, '\\': 24, ']': 25,
        '^': 26, '_': 27, '`': 28, '{': 29, '|': 30, '}': 31, '~': 32, ' ': 33
    }
}

ReverseLetters = {
    'lowercase': {i: chr(i + 96) for i in range(1, 27)},
    'uppercase': {i: chr(i + 64) for i in range(1, 27)},
    'digits': {i+1: str(i) for i in range(10)},
    'punctuation': {
        1: '!', 2: '"', 3: '#', 4: '$', 5: '%', 6: '&', 7: "'", 8: '(', 9: ')', 10: '*', 11: '+', 12: ',', 13: '-',
        14: '.', 15: '/', 16: ':', 17: ';', 18: '<', 19: '=', 20: '>', 21: '?', 22: '@', 23: '[', 24: '\\', 25: ']',
        26: '^', 27: '_', 28: '`', 29: '{', 30: '|', 31: '}', 32: '~', 33: ' '
    }
}

category_map = {
    'numbersLowercase': 'transLowercase',
    'numbersUppercase': 'transUppercase',
    'numbersDigits': 'transDigits',
    'numbersPunctuation': 'transPunctuation'
}

# --- Step 1: Store positions of each char by category ---
numChar = {cat: {} for cat in category_map}

for index, ch in enumerate(message):
    if ch in Letters['lowercase']:
        numChar['numbersLowercase'].setdefault(ch, []).append(index)
    elif ch in Letters['uppercase']:
        numChar['numbersUppercase'].setdefault(ch, []).append(index)
    elif ch in Letters['digits']:
        numChar['numbersDigits'].setdefault(ch, []).append(index)
    elif ch in Letters['punctuation']:
        numChar['numbersPunctuation'].setdefault(ch, []).append(index)

# --- Step 2: Shift each character's number by key with wrapping ---
charDigi = {cat: [] for cat in category_map}

for category in charDigi:
    if category == 'numbersLowercase':
        source_dict = Letters['lowercase']
    elif category == 'numbersUppercase':
        source_dict = Letters['uppercase']
    elif category == 'numbersDigits':
        source_dict = Letters['digits']
    elif category == 'numbersPunctuation':
        source_dict = Letters['punctuation']
    
    length = len(source_dict)
    for char in numChar[category]:
        original_value = source_dict[char]
        shifted = original_value + key
        while shifted > length:
            shifted -= length
        charDigi[category].extend([shifted] * len(numChar[category][char]))

# --- Step 3: Convert numbers back to characters ---
translatedText = {
    'transLowercase': [],
    'transUppercase': [],
    'transDigits': [],
    'transPunctuation': []
}

for category in charDigi:
    if category == 'numbersLowercase':
        rev_dict = ReverseLetters['lowercase']
    elif category == 'numbersUppercase':
        rev_dict = ReverseLetters['uppercase']
    elif category == 'numbersDigits':
        rev_dict = ReverseLetters['digits']
    elif category == 'numbersPunctuation':
        rev_dict = ReverseLetters['punctuation']

    for number in charDigi[category]:
        translatedText[category_map[category]].append(rev_dict[number])

# --- Step 4: Rebuild message ---
shiftedMessageBroken = [' '] * len(message)

for category in category_map:
    trans_key = category_map[category]
    for char in numChar[category]:
        for pos in numChar[category][char]:
            shiftedMessageBroken[pos] = translatedText[trans_key].pop(0)

# --- Output ---
print("\nOriginal message:")
print(message)
print("\nShifted message:")
print(''.join(shiftedMessageBroken))
