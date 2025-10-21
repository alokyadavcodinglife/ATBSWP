import random, os, copy

capitals = {"Alabama":"Montgomery","Alaska":"Juneau","Arizona":"Phoenix","Arkansas":"Little Rock","California":"Sacramento",
            "Colorado":"Denver","Connecticut":"Hartford","Delaware":"Dover","Florida":"Tallahassee","Georgia":"Atlanta",
            "Hawaii":"Honolulu","Idaho":"Boise","Illinois":"Springfield","Indiana":"Indianapolis","Iowa":"Des Moines","Kansas":"Topeka",
            "Kentucky":"Frankfort","Louisiana":"Baton Rouge","Maine":"Augusta","Maryland":"Annapolis","Massachusetts":"Boston",
            "Michigan":"Lansing","Minnesota":"Saint Paul","Mississippi":"Jackson","Missouri":"Jefferson City","Montana":"Helena",
            "Nebraska":"Lincoln","Nevada":"Carson City","New Hampshire":"Concord","New Jersey":"Trenton","New Mexico":"Santa Fe",
            "New York":"Albany","North Carolina":"Raleigh","North Dakota":"Bismarck","Ohio":"Columbus","Oklahoma":"Oklahoma City",
            "Oregon":"Salem","Pennsylvania":"Harrisburg","Rhode Island":"Providence","South Carolina":"Columbia","South Dakota":"Pierre",
            "Tennessee":"Nashville","Texas":"Austin","Utah":"Salt Lake City","Vermont":"Montpelier","Virginia":"Richmond","Washington":"Olympia",
            "West Virginia":"Charleston","Wisconsin":"Madison","Wyoming":"Cheyenne"}


questions = [
    "What is the capital of {capital}?",
    "What state is {valCapital} in?"
]


folder = "/Users/alokyadav/Downloads/Coding/Python/ATBSWP/chapter9/Quiz"
os.makedirs(folder, exist_ok=True)  # Creates folder if it doesn't exist
answer_lists = []
for i in range(1, 36):

    answer_list = []
    filename = os.path.join(folder, f"Quiz_{i}.txt")
    with open(filename, "w") as f:
        f.write(f"Quiz {i} inside folder.\n")

        copy_list_answers = copy.deepcopy(capitals)
        l = list(copy_list_answers.items())
        random.shuffle(l)
        d_shuffled = dict(l)
        o = 80
        for g in l:
            f.write(f'What is the capital of {g[0]}?'.center(o,'-'))
            m = random.randint(0,3)
            answer_list.append(m)
            if m == 1:
                f.write(f'\na) {g[1]}'.ljust(o, '-'))
                f.write(f'\nb) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nc) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nd) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write('\n'*5)
            elif m == 2:
                f.write(f'\na) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nb) {g[1]}'.ljust(o, '-'))
                f.write(f'\nc) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nd) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write('\n'*5)
            elif m == 3:
                f.write(f'\na) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nb) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nc) {g[1]}'.ljust(o, '-'))
                f.write(f'\nd) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write('\n'*5)
            else:
                f.write(f'\na) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nb) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nc) {random.choice(list(capitals))}'.ljust(o, '-'))
                f.write(f'\nd) {g[1]}'.ljust(o, '-'))
                f.write('\n'*5)

    filename = os.path.join(folder, f"answer_{i}.txt")
    with open(filename, "w") as f:
        f.write(f"Answer Sheet {i} inside folder.\n")
        a = 1
        for items in answer_list:
            if items == 0:
                f.write(f'A is the answer to {a} \n' )
            elif items == 1:
                f.write(f'B is the answer to {a} \n' )
            elif items == 2:
                f.write(f'C is the answer to {a} \n' )
            else:
                f.write(f'D is the answer to {a} \n' )
            a += 1
            

