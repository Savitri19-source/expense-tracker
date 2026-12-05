# Expense Tracker(CLI)

A simple command-line app to record,view,and total your daily expenses. Data is saved in a local JSON file.

## Features
- Add expenses with amount, category, and description
- Input validation (amount must be a positive number)
- View all saved expenses
- Calculate total spending
- Persistent storage using 'expenses.json'
- Handles missing or corrupted data files

## Tech Stack
- python 3
- 'json' and 'os' 

## How to run
''' bash
git clone https://github.com/YOUR-USERNAME/expense-tracker.git
cd expense-tracker
python expense_tracker.py
'''

## Usage
''' 
---EXPENSE TRACKER---
1. Add expense.
2. View expense.
3. Total expense.
4. Exit
'''

Example expense entry:
'''
json
{"amount":100,"category":"Food","description":"Lunch"}
'''

## project Structure
'''
expense-tracker/
-expense_tracker.py
-expenses.json
-README.md
-test.py
'''

## Future Improvements
- Filter by category
- Delete/edit expenses
- Add dates to expenses
- Monthly summary reports
- Convert to a Django REST API

## Author
Savitri, Python Backend Developer