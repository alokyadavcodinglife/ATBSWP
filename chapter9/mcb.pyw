import sys
import pyperclip
import shelve

# Open the shelf with writeback=True to ensure mutable objects like lists save properly
mcbShelf = shelve.open('mcb', writeback=True)

# Check minimum arguments for mode and keyphrase
if len(sys.argv) < 3:
    print('Usage: python mcb.pyw [mode] [keyphrase] [item_index]')
    print('Modes: save, load, list, delete')
    sys.exit()

mode = sys.argv[1].lower()
keyphrase = sys.argv[2]

# Ensure the key exists and is always a list
if keyphrase not in mcbShelf:
    mcbShelf[keyphrase] = []
elif not isinstance(mcbShelf[keyphrase], list):
    mcbShelf[keyphrase] = [mcbShelf[keyphrase]]

# Save mode: append clipboard contents
if mode == 'save':
    mcbShelf[keyphrase].append(pyperclip.paste())
    print(f"Saved clipboard content to '{keyphrase}'.")

# Load mode: copy a specific item from the list
elif mode == 'load':
    if len(sys.argv) < 4:
        print("Error: You must specify the item index to load.")
        sys.exit()
    try:
        item = int(sys.argv[3])
        pyperclip.copy(mcbShelf[keyphrase][item])
        print(f"Successfully copied '{keyphrase}' item #{item} to clipboard.")
    except ValueError:
        print("Error: Item index must be a number.")
        sys.exit()
    except IndexError:
        print(f"Error: Item index {item} is out of range. Use list mode to see available items.")
        sys.exit()

# List mode: show all stored items for the key
elif mode == 'list':
    if keyphrase in mcbShelf:
        if len(mcbShelf[keyphrase]) <= 0:
            print(f'No entries found for "{keyphrase}" ')
        for i, value in enumerate(mcbShelf[keyphrase]):
            print(f"{i}: {value}")
    else:
        print(f"No entries found for '{keyphrase}'.")

elif mode == 'delete':
    if keyphrase in mcbShelf:
        try:
            if keyphrase == 'all':
                for i in mcbShelf:
                    del mcbShelf[i]
            else:
                item = int(sys.argv[3])
                del mcbShelf[keyphrase][item]
                print(f"Successfully deleted '{keyphrase}' item #{item} from mcb")
                
        except ValueError:
            print("Error: Item index must be a number.")
            sys.exit()

    else:
        print(f"No entries found for '{keyphrase}'.")

else:
    print("Error: Mode not found. Available modes: save, load, list.")

# Close the shelf
mcbShelf.close()
