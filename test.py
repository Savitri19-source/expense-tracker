import json

import os

file_path = r"D:\keert_python\expenses.json"

if os.path.exists(file_path):
    
  with open(file_path,"r",encoding="utf-8") as file:
      expenses = json.load(file)
else:
    expenses = []
    
amount = float(input("Enter amount: "))
category = input("Enter category: ")
description = input("Enter description: ")

expense = {
    "amount":amount,
    "category":category,
    "description":description
}
    
expenses.append(expense)  

with open(file_path,"w",encoding="utf-8") as file:
      json.dump(expenses,file,indent=4)
      
print("\nYour expenses saved successfully!")


print("\nYour saved expenses:")
   
for expense in expenses:
    print("Amount:",expense["amount"])
    print("description:",expense["description"])
    print("category:",expense["category"])
    print()