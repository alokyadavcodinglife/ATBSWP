import pandas as pd
import sys

# Path to CSV file
csv_file_path = 'purchase_data.csv'

# Try to load existing CSV or start fresh
try:
    purchase_data = pd.read_csv(csv_file_path)
    print("Loaded previous purchase data:")
    print(purchase_data)
except FileNotFoundError:
    print("No previous purchase data found. Starting fresh.")
    purchase_data = pd.DataFrame(columns=['Purchase Amount', 'Date', 'Time', 'Card'])

# Function to add a purchase to the DataFrame
def add_purchase(amount, date, time, card):
    global purchase_data
    new_purchase = pd.DataFrame({
        'Purchase Amount': [amount],
        'Date': [date],
        'Time': [time],
        'Card': [card]
    })
    purchase_data = pd.concat([purchase_data, new_purchase], ignore_index=True)

# Mode 1: Command-line arguments
if len(sys.argv) == 5:
    try:
        amount = float(sys.argv[1])
        date = sys.argv[2]
        time = sys.argv[3]
        card = sys.argv[4]
        add_purchase(amount, date, time, card)
        print(f"Added: ${amount} on {date} at {time} using {card}")
    except ValueError:
        print("Invalid purchase amount. Please enter a number.")
        sys.exit(1)

# Mode 2: Interactive input
elif len(sys.argv) == 1:
    while True:
        try:
            amount = float(input("What was the purchase amount? "))
            date = input("What was the Date? (Format: YYYY-MM-DD) ")
            time = input("What was the time? (Format: HH:MM) ")
            card = input("Which card was used? ")
            add_purchase(amount, date, time, card)
        except ValueError:
            print("Invalid input. Try again.")
            continue

        another = input("Do you want to add another purchase? (y/n): ").lower()
        if another != 'y':
            break

# Invalid usage
else:
    print("Usage:")
    print("  python Simple_bill.py                # interactive mode")
    print("  python Simple_bill.py amount date time card")
    print("     e.g. python mclip.py 12.99 2025-07-22 18:40 Visa")
    sys.exit(1)

# Preprocess & display results
purchase_data['Date'] = purchase_data['Date'].apply(lambda x: x + ' 00:00:00' if len(x) == 10 else x)
purchase_data['DateTime'] = pd.to_datetime(purchase_data['Date'] + ' ' + purchase_data['Time'], errors='coerce')
purchase_data = purchase_data.sort_values(by='DateTime', ascending=False)

# Summary
total_amount = purchase_data['Purchase Amount'].sum()
print(f"Total Purchase Amount: {total_amount}")
print("Card Usage Count:\n", purchase_data['Card'].value_counts())
print("Total Purchase Amount per Card:\n", purchase_data.groupby('Card')['Purchase Amount'].sum())
print("Final Purchase Data:\n", purchase_data)

# Save
purchase_data.to_csv(csv_file_path, index=False)
print(f"Data saved to {csv_file_path}")
