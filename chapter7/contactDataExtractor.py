import re, pyperclip

phoneNoRegex = re.compile(r'(?:\+\d[\s\W_])?(?:(?:\d)?\d\d)?[\s\W_]\d\d\d[\s\W_]\d\d\d\d')
emailRegex = re.compile(r'\w+@\w+\.\w+')

text = pyperclip.paste()

phoneNo = phoneNoRegex.findall(text)
email = emailRegex.findall(text)


print('Emails:', email)
print("Phone Numbers:", phoneNo)


""" Contact Us
Reach Us by Email - email is the best way to reach us
General inquiries or help with an order: info@nostarch.com
Bulk orders and special sales questions: sales@nostarch.com
Academic requests: academic@nostarch.com (Further information)
Conference and event inquiries: conferences@nostarch.com
Errata - please send any errata reports to: errata@nostarch.com
Media requests: media@nostarch.com
Proposals or editorial inquiries: editors@nostarch.com
Rights inquiries: rights@nostarch.com (Further information)
Interested in working with us? 
View our current job openings
Physical Address
No Starch Press Inc
245 8th Street
San Francisco, CA 94103
USA

Mailing Address
No Starch Press Inc
329 Primrose Road,  #42
Burlingame, CA 94010-4093
USA

Phone: 800.420.7240 or +1 415.863.9900
Fax: +1 415.863.9950 677-5784

Reach Us on Social Media
Twitter Facebook Instagram Linkedin Pinterest

"""