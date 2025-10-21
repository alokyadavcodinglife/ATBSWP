#! python3

import sys, pyperclip

TEXT = {
    'agree': [
        'I completely agree with what you are saying',
        'Yea, you are right',
        'Sounds good',
        'Absolutely, that makes sense',
        'I’m with you on that one',
        'Totally valid point'
    ],
    'no': [
        'No thanks',
        'I don’t think that’s the best option',
        'I don’t want to do that',
        'Not really interested',
        'I’m going to pass on that',
        'I disagree with that idea'
    ],
    'question': [
        'Why do that?',
        'What was their purpose?',
        'How did you manage to do that?',
        'Can you explain more?',
        'What makes you think that?',
        'What’s the reasoning behind it?'
    ],
    'greeting': [
        'Hello!',
        'Hey there',
        'Hola',
        '안녕하세요',
        'Hi, how are you?',
        'Good to see you!',
        'Greetings!',
        'Heya!'
    ],
    'thanks': [
        'Thank you so much!',
        'Really appreciate it',
        'Thanks a ton!',
        'Much obliged',
        'Cheers!',
        'Thanks a lot for your help'
    ],
    'apology': [
        'I’m really sorry about that.',
        'Please forgive me.',
        'My apologies.',
        'Didn’t mean to upset you.',
        'I take full responsibility.'
    ],
    'farewell': [
        'Goodbye!',
        'See you later!',
        'Take care!',
        'Catch you later!',
        'Until next time!',
        'Peace out!'
    ],
    'email': lambda: f"Hello {input('Name: ')},\n\nI hope you are doing well. I am writing to inform you that {input('What did you do? ')}.\n\nSincerely,\nAlok Yadav"
}

if len(sys.argv) < 3:
    print('Usage Error: python mclip.py [keyphrase] [item_index] - copy phrase text')
    sys.exit()

keyphrase = sys.argv[1]
try:
    item = int(sys.argv[2])
except ValueError:
    print("Item index must be a number.")
    sys.exit()

if keyphrase in TEXT:
    if isinstance(TEXT[keyphrase], list):
        try:
            pyperclip.copy(TEXT[keyphrase][item])
            print(f'Text for "{keyphrase}" index {item} copied to clipboard.')
        except IndexError:
            print(f"No item at index {item} in '{keyphrase}' list.")
    elif callable(TEXT[keyphrase]):
        pyperclip.copy(TEXT[keyphrase]())
        print(f"Custom '{keyphrase}' message copied to clipboard.")
else:
    print(f'No text found for keyphrase "{keyphrase}". Please update the database.')
