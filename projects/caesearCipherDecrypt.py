import sys

Letters = {
    'lowercase': {chr(i + 96): i for i in range(1, 27)},
    'uppercase': {chr(i + 64): i for i in range(1, 27)},
    'digits': {str(i): i + 1 for i in range(10)},
    'punctuation': {
        '!': 1, '"': 2, '#': 3, '$': 4, '%': 5, '&': 6, "'": 7, '(': 8, ')': 9, '*': 10, '+': 11, ',': 12, '-': 13,
        '.': 14, '/': 15, ':': 16, ';': 17, '<': 18, '=': 19, '>': 20, '?': 21, '@': 22, '[': 23, '\\': 24, ']': 25,
        '^': 26, '_': 27, '`': 28, '{': 29, '|': 30, '}': 31, '~': 32, ' ': 33
    }
}

ReverseLetters = {
    'lowercase': {i: chr(i + 96) for i in range(1, 27)},
    'uppercase': {i: chr(i + 64) for i in range(1, 27)},
    'digits': {i + 1: str(i) for i in range(10)},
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

reverse_category_map = {v: k for k, v in category_map.items()}


def decrypt_message(encrypted_message, key):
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

    charDigi_decrypted = {
        'numbersLowercase': [],
        'numbersUppercase': [],
        'numbersDigits': [],
        'numbersPunctuation': []
    }

    for category in charDigi:
        source_dict = Letters[category.replace('numbers', '').lower()]
        length = len(source_dict)
        for num in charDigi[category]:
            newNum = (num - key - 1) % length + 1
            charDigi_decrypted[category].append(newNum)

    translatedText_decrypted = {
        'transLowercase': [],
        'transUppercase': [],
        'transDigits': [],
        'transPunctuation': []
    }

    for category in category_map:
        for char in charDigi_decrypted[category]:
            reverse_dict = ReverseLetters[category.replace('numbers', '').lower()]
            translatedText_decrypted[category_map[category]].append(reverse_dict[char])

    shiftedMessageBroken = [' '] * len(encrypted_message)

    for category in category_map:
        for char in numChar[category]:
            for idx in numChar[category][char]:
                shiftedMessageBroken[idx] = translatedText_decrypted[category_map[category]].pop(0)

    return ''.join(shiftedMessageBroken)


# --- Main Execution ---
try:
    if len(sys.argv) >= 3:
        enc_msg = sys.argv[1]
        key = int(sys.argv[2])
    else:
        raise Exception("Insufficient CLI args")
except:
    while True:
        enc_msg = input('What is the message you want to convert? ')
        if enc_msg.isascii():
            key = input('Input the given key to continue: ')
            if key.isdecimal():
                key = int(key)
                break
            else:
                print('Please enter only numbers.')
        else:
            print('Please enter a message with only letters, numbers, and punctuation.')

original_msg = decrypt_message(enc_msg, key)
print("\nDecrypted message:")
print(original_msg)
