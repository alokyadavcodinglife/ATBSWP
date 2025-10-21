import pyinputplus as pyip
import time

while True:
    prompt = 'Would you like to know how to keep an idiot busy for hours?'
    response = pyip.inputYesNo(prompt)
    if response == 'no':
        break
text = 'Have a nice day... idiot'
for char in text:
    print(char, end = "", flush = True )
    time.sleep(0.1)
print()