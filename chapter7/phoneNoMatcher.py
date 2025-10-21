import re

phoneNoRegex = re.compile(r'(\d?\d\d[\s\W_])?\d\d\d[\s\W_]\d\d\d\d')
mo1 = phoneNoRegex.search('My phone number is 054-316_9009, and 050.125.8804')

print(mo1.group())