from pathlib import Path
import shutil

# current working directory
cwd = Path.cwd()
print("Current working dir:", cwd)

# parent of current working directory
parent = cwd.parent
print("Parent dir:", parent)

src = cwd/ 'database'/ 'spam.txt'

# example copy
shutil.move( src,  cwd )
