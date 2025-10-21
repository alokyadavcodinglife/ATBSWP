import re, pyperclip

date = pyperclip.paste()

dateRegex = re.compile(r'(?:\d)?\d[^\w\d](?:\d)?\d[^\w\d](?:\d\d)?\d\d')

month_days = {
    "1": 31,
    "2": 28,  # 29 in leap years
    "3": 31,
    "4": 30,
    "5": 31,
    "6": 30,
    "7": 31,
    "8": 31,
    "9": 30,
    "10": 31,
    "11": 30,
    "12": 31
}

dates = (dateRegex.findall(date))

"""
We started the project on 1/1/20 and saw the first milestone achieved by 05/12/2023. 
The next review is scheduled for 9/8/2025, with a final deadline on 15/11/2024. Some 
reports mention dates like 32/4/21 or 7/7/2022 for smaller tasks. Remember to submit 
your feedback by 31/9/2025 to stay on track.

"""
cleanDates = []
for x in dates:
    cleanDates.append(re.sub(r'[^\w]+', '/', x))

month = []
day = []
year = []
for x in cleanDates:
    parts = x.split('/')
    day.append(parts[0])
    month.append(parts[1])
    year.append(parts[2])





    


for x in range(len(cleanDates)):
    if int(day[x]) > int(month_days[month[x]]):
        break
    print(f'{day[x]}/{month[x]}/{year[x]}')

