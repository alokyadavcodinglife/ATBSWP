import sys

Letters = {
    'lowercase': {chr(i + 96): i for i in range(1, 27)},
    'uppercase': {chr(i + 64): i for i in range(1, 27)},
    'digits': {str(i): i+1 for i in range(10)},  # 1-based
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

def shift_number(num, key, length, encrypt=True):
    if encrypt:
        return (num - 1 + key) % length + 1
    else:
        return (num - 1 - key) % length + 1

def cipher_message(message, key):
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
        else:
            # Keep unknown characters as is by storing in punctuation with a unique number
            numChar['numbersPunctuation'].setdefault(ch, []).append(index)

    charDigi = {
        'numbersLowercase': [],
        'numbersUppercase': [],
        'numbersDigits': [],
        'numbersPunctuation': []
    }

    for category in charDigi:
        source_dict = Letters.get(category.replace('numbers', '').lower(), Letters['punctuation'])
        for char in numChar[category]:
            occurrences = len(numChar[category][char])
            num_val = source_dict.get(char)
            # If char not found (like unknown char), just add the char as is (no shift)
            if num_val is None:
                # Append the char itself multiple times for occurrences, to restore later
                charDigi[category].extend([char] * occurrences)
            else:
                length = len(source_dict)
                shifted_num = shift_number(num_val, key, length, encrypt=True)
                charDigi[category].extend([shifted_num] * occurrences)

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

    for category in category_map:
        reverse_dict = ReverseLetters.get(category_map[category].replace('trans', '').lower(), ReverseLetters['punctuation'])
        for val in charDigi[category]:
            if isinstance(val, str):
                # It was an unknown char, just append as is
                translatedText[category_map[category]].append(val)
            else:
                translatedText[category_map[category]].append(reverse_dict[val])

    shiftedMessageBroken = [' '] * len(message)
    for category in category_map:
        for char in numChar[category]:
            for pos in numChar[category][char]:
                shiftedMessageBroken[pos] = translatedText[category_map[category]].pop(0)

    return ''.join(shiftedMessageBroken)

def decrypt_message(encrypted_message, key):
    # Works same as cipher but decrypt=True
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
        else:
            numChar['numbersPunctuation'].setdefault(ch, []).append(index)

    charDigi = {
        'numbersLowercase': [],
        'numbersUppercase': [],
        'numbersDigits': [],
        'numbersPunctuation': []
    }

    for category in charDigi:
        source_dict = Letters.get(category.replace('numbers', '').lower(), Letters['punctuation'])
        for char in numChar[category]:
            occurrences = len(numChar[category][char])
            num_val = source_dict.get(char)
            if num_val is None:
                charDigi[category].extend([char] * occurrences)
            else:
                length = len(source_dict)
                shifted_num = shift_number(num_val, key, length, encrypt=False)
                charDigi[category].extend([shifted_num] * occurrences)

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

    for category in category_map:
        reverse_dict = ReverseLetters.get(category_map[category].replace('trans', '').lower(), ReverseLetters['punctuation'])
        for val in charDigi[category]:
            if isinstance(val, str):
                translatedText[category_map[category]].append(val)
            else:
                translatedText[category_map[category]].append(reverse_dict[val])

    shiftedMessageBroken = [' '] * len(encrypted_message)
    for category in category_map:
        for char in numChar[category]:
            for pos in numChar[category][char]:
                shiftedMessageBroken[pos] = translatedText[category_map[category]].pop(0)

    return ''.join(shiftedMessageBroken)


if __name__ == "__main__":
    # Example usage:
    if len(sys.argv) < 4:
        print("Usage:\n  To encrypt: python script.py encrypt 'message' key\n  To decrypt: python script.py decrypt 'message' key")
        sys.exit()

    mode = sys.argv[1].lower()
    message = sys.argv[2]
    try:
        key = int(sys.argv[3])
        if key < 0:
            raise ValueError()
    except ValueError:
        print("Key must be a non-negative integer.")
        sys.exit()

    if mode == 'encrypt':
        result = cipher_message(message, key)
        print("Encrypted message:")
        print(result)
    elif mode == 'decrypt':
        result = decrypt_message(message, key)
        print("Decrypted message:")
        print(result)
    else:
        print("Invalid mode. Use 'encrypt' or 'decrypt'.")
