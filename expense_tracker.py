from cmath import exp
import json
import os

file_path = "expenses.json"

def save_expenses(expenses):
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(expenses,file,indent=4)
    

def load_expense():
   if os.path.exists(file_path):
        try:
          with open(file_path,"r",encoding="utf-8") as file:
            expenses = json.load(file)
            
            if not isinstance(expenses, list):
                print("Warning:Expense data must be a list.")
                expense = []
        except json.JSONDecodeError:
          print("Warning: JSON file is invalid.")
          expenses = []
        
   else:
      expenses = []
      
   return expenses

def add_expenses(expenses):
    print("Add expenses selected!")
            
    while True:
                add = input("Add expenses or type 'done' to finish!: ")  
                
                if add.strip().lower() == 'done':
                 break  
                
                while True:
                    try:
                      amount = float(input("Enter Amount: "))
                      if amount<=0:
                          print("Amount must be greater than zero.")
                          continue
                      
                      break
                    except ValueError:
                        print("Please enter a valid number.")
                category = (input("Enter Category: ")).strip()
                description = str(input("Enter description: ")).strip()
                
                expense = {
                    "amount":amount,
                    "category": category,
                    "description": description,
                 }
                
                expenses.append(expense)
    save_expenses(expenses)
                        
    print("Expense saved successfully!")
    
def view_expenses(expenses):
    print("View Expenses selected!")
            
    if not expenses:
                print("No expenses recorded yet.")
    else:
                print("\n---YOUR EXPENSE---")
            
                for expense in expenses:
                 print("Amount:",expense["amount"])
                 print("Category:",expense["category"])
                 print("description:",expense["description"])
                 print()
                 
def calculate_total(expenses):
    print("total expenses selected")
    total = 0
    
    for expense in expenses:
        total +=expense["amount"]
        
    print("Your total eexpenses:",total)

def main():
    expenses = load_expense()
    
    while True:
      print("\n----EXPENSE TRACKER----")
      print("1.Add expense.")
      print("2.view expense.")
      print("3.total expense.")
      print("4.Exit")
    
      try:
       choice = int(input("Enter your choice: "))
      except ValueError:
         print("Please enter a number from 1 to 4.")
         continue
    
      if choice == 1:
        add_expenses(expenses)
        
      elif choice == 2:
        view_expenses(expenses)
        
    
        
      elif choice == 3:
        calculate_total(expenses)
        
      elif choice == 4:
        print("Exitingg...")
        break
        
      else:
       print("Invalid choice!, Enter the correct one!!!!")
       
if  __name__ =="__main__":
    main()
    
         
