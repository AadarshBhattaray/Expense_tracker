from .storage import load_expenses, save_expenses
from .models import Expense

def get_all():
    return load_expenses()

def add(amount, category, description):
    expenses = load_expenses()
    new_id = expenses[-1]['id'] + 1 if expenses else 1
    exp = Expense(new_id, amount, category, description).__dict__
    expenses.append(exp)
    save_expenses(expenses)
    return exp

def delete(exp_id):
    expenses = load_expenses()
    expenses = [e for e in expenses if e['id'] != exp_id]
    save_expenses(expenses)

def update(exp_id, amount=None, category=None, description=None):
    expenses = load_expenses()
    for e in expenses:
        if e['id'] == exp_id:
            if amount: e['amount'] = amount
            if category: e['category'] = category
            if description: e['description'] = description
            break
    save_expenses(expenses)

def summary():
    expenses = load_expenses()
    total = sum(e['amount'] for e in expenses)
    categories = {}
    for e in expenses:
        categories[e['category']] = categories.get(e['category'], 0) + e['amount']
    return total, categories
