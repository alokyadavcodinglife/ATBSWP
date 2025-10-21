import sys


try:
    if len(sys.argv) < 1:
        print('Usage Error: python caesearCipherBruteForce.py [decrypting message] ')
        sys.exit()

    BrutingMessage = sys.argv[1]
except:
    BrutingMessage = input('Enter an encrypted message to brute force crack it: ')

Letters = {
    'lowercase': {chr(i + 96): i for i in range(1, 27)},
    'uppercase': {chr(i + 64): i for i in range(1, 27)},
    # Change digits to 1-based indexing:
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
    # Also change digits to 1-based:
    'digits': {i+1: str(i) for i in range(10)},
    'punctuation': {
        1: '!', 2: '"', 3: '#', 4: '$', 5: '%', 6: '&', 7: "'", 8: '(', 9: ')', 10: '*', 11: '+', 12: ',', 13: '-',
        14: '.', 15: '/', 16: ':', 17: ';', 18: '<', 19: '=', 20: '>', 21: '?', 22: '@', 23: '[', 24: '\\', 25: ']',
        26: '^', 27: '_', 28: '`', 29: '{', 30: '|', 31: '}', 32: '~', 33: ' '
    }
}

def decrypt_message(encrypted_message, key):
    # 1. Categorize characters and store their positions
    numChar = {
        'numbersLowercase': {},
        'numbersUppercase': {},
        'numbersDigits': {},
        'numbersPunctuation': {}
    }

    for index, ch in enumerate(encrypted_message):
        if ch in Letters['lowercase']:
            numChar['numbersLowercase'].setdefault(ch, []).append(index)
        elif ch in Letters['uppercase']:
            numChar['numbersUppercase'].setdefault(ch, []).append(index)
        elif ch in Letters['digits']:
            numChar['numbersDigits'].setdefault(ch, []).append(index)
        elif ch in Letters['punctuation']:
            numChar['numbersPunctuation'].setdefault(ch, []).append(index)

    # 2. Convert chars to their numeric values, keep order by duplicating for occurrences
    charDigi = {
        'numbersLowercase': [],
        'numbersUppercase': [],
        'numbersDigits': [],
        'numbersPunctuation': []
    }

    for category in charDigi:
        source_dict = Letters[category.replace('numbers', '').lower()]
        for char in numChar[category]:
            occurrences = len(numChar[category][char])
            num_val = source_dict[char]
            charDigi[category].extend([num_val] * occurrences)

    # 3. Decrypt by subtracting key with proper wrap-around
    charDigi_decrypted = {
        'numbersLowercase': [],
        'numbersUppercase': [],
        'numbersDigits': [],
        'numbersPunctuation': []
    }

    for category in charDigi_decrypted:
        source_dict = Letters[category.replace('numbers', '').lower()]
        length = len(source_dict)
        for num in charDigi[category]:
            newNum = (num - key - 1) % length + 1  # Correct modular wrap-around
            charDigi_decrypted[category].append(newNum)

    # 4. Map decrypted numbers back to characters
    translatedText_decrypted = {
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
        for char in charDigi_decrypted[category]:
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
            translatedText_decrypted[category_map[category]].append(newChar) 

    shiftedMessageBroken = [' '] * len(BrutingMessage)

    for category in category_map:
        for char in numChar[category]:
            for items in numChar[category][char]:
                shiftedMessageBroken[items] = translatedText_decrypted[category_map[category]].pop(0)

    return ''.join(shiftedMessageBroken)

    




print(BrutingMessage)
for i in range(1,27):
    print(decrypt_message(BrutingMessage,i))
    