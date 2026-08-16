import json
expenses = []


class Expense:
    def __init__(self, id, amount, category, description, date):
        self.id = id
        if amount < 0:
            raise ValueError("Invalid amount.")
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date


def main():
    load_expenses()
    while True:
        show_menu()
        choice = get_choice()
        handle_choice(choice, expenses)
    


def show_menu():
    print("Menu: Select an option: ")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expenses")
    print("4. View Spending Summary")
    print("5. Delete Expense")
    print("6. Exit\n")


def get_choice():
    choice = input("Choose an option: ")
    return choice


def handle_choice(choice, expenses):
    if choice == '1':
        add_expense()
    elif choice == '2':
       view_expenses()
    elif choice == '3':
        search_expenses()
    elif choice == '4':
        view_summary()
    elif choice == '5':
        delete_expense()
    elif choice == '6':
        print("\nThanks for using Personal Expense Tracker.")
        print("Goodbye")
        exit()
    else:
        print("Invalid choice. Please try again.")


def add_expense():
    while True:
        try:
            amount = float(input("Enter amount: ₦"))
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    category = input("Category: ")
    description = input("Description: ")
    date = input("Enter date (YYYY-MM-DD): ")

    new_id = len(expenses) + 1
    expense = Expense(new_id, amount, category, description, date)
    expenses.append(expense)
    save_expenses()
    print("Added Successfully!")


def view_expenses():
    if not expenses:
        print("No expenses yet.")
        return

    print("\nYOUR EXPENSES")
    print("-" * 60)
    print(f"{'ID':<5} {'DATE':<15} {'CATEGORY':<15} {'AMOUNT'}")
    print("-" * 60)
    total = 0
    for expense in expenses:
        print(f"{expense.id:<5} {expense.date:<15} {expense.category:<15} ₦{expense.amount:,.2f}")
        total += expense.amount
    print("-" * 60)
    print(f"Total: ₦{total:,.2f}\n")
    
def save_expenses():
    data = []
    for expense in expenses:
        data.append({
    "id": expense.id,
    "amount": expense.amount,
    "category": expense.category,
    "description": expense.description,
    "date": expense.date
})
    with open("expenses.json", "w") as file:
        json.dump(data, file, indent=4)
        
def load_expenses():
    try:
        with open('expenses.json', 'r') as file:
            data = json.load(file)
            
            for item in data:
                expense = Expense(
                    id=item["id"],
                    amount=item["amount"],
                    category=item["category"],
                    description=item["description"],
                    date=item["date"]
                )
                expenses.append(expense)
                
    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        pass
    
def search_expenses():
    if not expenses:
        print("No expenses yet.")
        return
    print("\nSearch by:")
    print("1. Category")
    print("2. Date")
    print("3. Description")    

    search = input("Choose an option: ")
    
    if search == '1':
        term = input("Enter Category: ")
        results = [e for e in expenses if e.category.lower() == term.lower()]
    elif search == '2':
        term = input("Enter date (YYYY-MM-DD): ")
        results = [e for e in expenses if e.date == term]
        
    elif search == '3':
        term = input("Keyword: ")
        results = [e for e in expenses if term.lower() in e.description.lower()]
        
    else:
        print("Invalid choice")
        return
    
    if not results:
        print("No matching expenses found.")
        return
    
    print(f"\nResults for: {term}")
    print("-" * 60)
    print(f"{'ID':<5} {'DATE':<15} {'CATEGORY':<15} {'AMOUNT'}")
    print("-" * 60)
    total = 0
    for expense in results:
        print(f"{expense.id:<5} {expense.date:<15} {expense.category:<15} ₦{expense.amount:,.2f}")
        total += expense.amount
    print("-" * 60)
    print(f"Total: ₦{total:,.2f}\n")
    
    
def view_summary():
    if not expenses:
        print("No expenses yet.")
        return
    
    total = 0
    for expense in expenses:
            total += expense.amount
            
    category_totals = {}
    for expense in expenses:
        if expense.category not in category_totals:
            category_totals[expense.category] = 0
        category_totals[expense.category] += expense.amount
        
    highest_category = max(category_totals, key=category_totals.get)
    average = total / len(expenses)

    print("   SPENDING SUMMARY    ")
    
    print(f"Total spent: ₦{total:,.2f}")
    print(f"Number of expenses: {len(expenses)}")
    print(f"Average expense: ₦{average:,.2f}\n")
    
    print("BY CATEGORY:")
    print("-" * 40)
    for category, amount in category_totals.items():
        print(f"{category:<20} ₦{amount:,.2f}")
    print("-" * 40)
    
    print(f"\nMost spent on: {highest_category} "
          f"(₦{category_totals[highest_category]:,.2f})")
    
    
def delete_expense():
    if not expenses:
        print("No expenses yet.")
        
        
        
    view_expenses()
        
    try:
        expense_id = int(input("Enter ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    found = None
    for expense in expenses:
        if expense.id == expense_id:
            found = expense
            break
        
    if found is None:
        print("Expense not found.")
        return
    print(f"\nExpense to delete:")
    print(f"ID: {found.id}")
    print(f"Category: {found.category}")
    print(f"Amount: ₦{found.amount:,.2f}")
    print(f"Description: {found.description}")
    print(f"Date: {found.date}")

    confirm = input("\nAre you sure? (y/n): ")

    if confirm.lower() == "y":
        expenses.remove(found)
        for i, expense in enumerate(expenses):
            expense.id = i + 1
            
            
        save_expenses()
        print("Deleted successfully!")
    else:
        print("Cancelled.")
        
def calculate_total(expense_list):
    total = 0
    for expense in expense_list:
        total += expense.amount
    return total

def calculate_category_totals(expense_list):
    category_totals = {}
    for expense in expense_list:
        if expense.category not in category_totals:
            category_totals[expense.category] = 0
        category_totals[expense.category] += expense.amount
    return category_totals

def filter_by_category(expense_list, category):
    return [e for e in expense_list if e.category.lower() == category.lower()]
    
    
    
                
            
    


if __name__ == "__main__":
    main()