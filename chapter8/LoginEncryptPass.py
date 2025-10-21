from pathlib import Path
from commandLine.CCipher import decrypt_message as dm

p = Path('spam.txt')

passcode = dm(p.read_text(), 13)

print(dm(p.read_text(), 13))
print(p.read_text())

def LoginPass(passcode):
    while True:
        print('What is the passcode to enter the account?')
        answer = input('    ')
        if answer == passcode:
            break
    print("Access Granted")

LoginPass(passcode)

