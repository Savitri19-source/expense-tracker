expenses = [
    {"amount":100,"category":"Food"},
    {"amount":200,"category":"Travel"},
    {"amount":150,"category":"Food"},
    {"amount":380,"category":"Shopping"},
    {"amount":500,"category":"Travel"},
          ]

def find_second_largest_expense(expenses):
    filtered_expense = []
    
    for expense in expenses:
        if expense["amount"]>limit:
            filtered_expense.append(expense)
            
    return filtered_expense
    
result = expenses_above_limit(expenses,80)

print(result)
