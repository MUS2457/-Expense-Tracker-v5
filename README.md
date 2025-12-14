# 💰 Expense Tracker v5

A modular, beginner‑friendly Python project designed to track daily expenses, analyze spending habits, and generate clear reports. This version focuses on **clean structure, real‑world logic, and data persistence**.

---

 Project Purpose

Expense Tracker v5 helps you:

* Record expenses with validation
* Analyze totals and categories
* Identify the most and least expensive products
* Save and reload data for long‑term tracking

This project was built to practice **thinking like a developer**, not just writing syntax.

---

 Features

 Input System

* Add expenses with:

  * Product name
  * Category (validated from a fixed list)
  * Price (validated, non‑negative)
* Handles invalid input safely

Calculations

* Total expenses
* Total per category
* Most expensive product
* Cheapest product

Storage

* Save raw expense data with timestamp
* Load previous expense history
* Uses JSON for structured data storage

 Modular Design
 
* Clear separation of concerns
* Easy to maintain and extend

---

## 📂 Project Structure

```
expense_tracker_v5/
│
├── data_input.py        # Collects and validates user input
├── calculate_tl.py     # Expense calculations & analysis
├── storage.py          # Save & load data (JSON)
├── main.py             # Program entry point & menu
└── expenses.json       # Saved expense data

---
#Concepts Practiced

* Lists of dictionaries
* Aggregation logic
* Input validation
* Error handling
* Modular programming
* File handling (JSON)
* Real‑world problem solving

 Use the menu to:

* Add expenses
* View totals
* Load saved history

---

 Future Improvements

 Weekly / monthly summaries
 Budget alerts
 CSV export
 Multiple users support
 Data visualization

---

👤 Author

**Amine Mustapha**
Self‑taught Python developer 

"I build projects to understand logic, not just pass tutorials.

This project represents consistent effort, real learning, and clean thinking — not rushed code.
