message = input('Please enter a message to be translated:')

VOWELS = ( 'a', 'e', 'i', 'o', 'u', 'y')

pigLatin = []
for word in message.split():
    prefixNonLetters = ''
    while len(word) > 0 and not word[0].isalpha():
        prefixNonLetters += word[0]
        word = word[1:]
    if len(word) == 0:
        pigLatin.apppend(prefixNonLetters)
        continue
    suffixNonLetter = ''
    while not word[-1].isalpha():
        suffixNonLetter+= word[-1]
        word = word[:-1]
    
    wasUpper = word.isupper()
    wasTitle = word.istitle()

    word = word.lower()

    prefixConstants = ''  
    
    while len(word) > 0 and not word[0] in VOWELS:
        prefixConstants += word[0]
        word = word[1:]

    if prefixConstants != '':
        word += prefixConstants +  'ay'
    else:
        word+= 'yay'
    
    if wasUpper:
        word = word.upper()
    if wasTitle:
        word = word.title()
    
    pigLatin.append(prefixNonLetters + word + suffixNonLetter)

print(" ".join(pigLatin))