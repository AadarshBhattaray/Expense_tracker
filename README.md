# 🧾 Expense Tracker (Pure Python CLI)

A simple and clean **command-line Expense Tracker** built using **pure Python**.  
This project helps you record daily expenses, categorize them, view summaries, and manage data easily — all from the terminal.

---

## 🚀 Features

- Add expenses with:
  - Amount  
  - Category  
  - Description  
  - Auto-generated date & ID
- View all expenses
- Update existing expenses
- Delete expenses
- Summary view:
  - Total spending  
  - Spending by category  
- JSON-based data storage
- Fully modular project structure

---


### 📌 Description of Each File

| File / Folder          | Purpose |
|------------------------|---------|
| `main.py`              | Entry point — starts the CLI app |
| `data/expenses.json`   | Stores all expense records |
| `models.py`            | Defines Expense dataclass |
| `storage.py`           | Handles loading/saving JSON data |
| `service.py`           | Expense logic: add, update, delete, summary |
| `cli.py`               | User interface — menus & prompts |

---


