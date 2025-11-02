import json
from datetime import datetime

file_path='expenses.json'

def load_file():
    
    try:
        with open(file_path, "r") as file:
            stored = json.load(file)
            # stored = file.readlines()
    except (FileNotFoundError):
       stored = []        
    return stored

def store_in_file(data:dict):
    expenses = load_file()
    expenses.append(data)
    with open(file_path, 'w') as file:
        json.dump(expenses, file, indent=4)
        
    return 

def render_report(data):
    print('===== Your Expenses Report =====')
    for record in data:
        print(f'Date: {record["date"]}')
        print(f'Category: {record['category']}')
        print(f'Description: {record["description"]}')
        print(f'Amount: {record["amount"]}\n')

# add expenses function
def add_expenses():
    
    print('File in the details below 👇🏼')
    # enter date
    date = input('Date(YYYY-MM-DD): ')
    while not date:
        date = input('Date(YYYY-MM-DD): ')

    # enter category
    category = input('Category: ')
    while not category:
        category = input('Category: ')

    # entr description
    description = input('Description: ')
    while not description:
        description = input('Description: ')

    # enter amount
    amount = input('Amount: ')
    try:
        amount = float(amount)
    except:
        amount = input('Amount: ') 

    # functions
    store_in_file({
        "date": date,
        "category": category,
        "description": description,
        "amount": amount,
    })
    
    print('\n ✅Expenses Added!')
    return

#  show all expenses
def show_all_expenses():
    all_expenses = load_file()
    
    render_report(all_expenses)
    return

# filter report by category
def show_by_category(category):
    all_expenses: list = load_file()
    
    filter = []
    for rec in all_expenses:
        if category == rec["category"]:
            filter.append(rec)
    
    render_report(filter)
    print(f'\n{category} category displayed!')
    return

# View Total amount
def total_spent():
    expenses = load_file()
    
    total =sum(exp["amount"] for exp in expenses)
    print(total)
    
    return

print(datetime.now())

while True:
    print('\nWelcome to My Expenses Tracker CLI\n\n=====Pick an option below to continue=====')
    print('1. Add Expenses \n2. View All Expenses \n3. Search By Catergory \n4. Total Amount Spent \nEnter key to Exit')
    option = input('Select an option: ')
    
    if (option == '1'):
        add_expenses()
    elif (option == '2'):
        show_all_expenses()
    elif (option == '3'):
        category = input(('Enter a category: '))
        show_by_category(category)
    elif (option == '4'):
        total_spent()
    else:
        break

# load_file()