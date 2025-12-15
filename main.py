import data_input
import calculate_tl
import storage


def menu():
    print("\n--- Expense Tracker ---")
    print("1. Exit")
    print("2. Add expenses")
    print("3. Load expenses")


while True:
    menu()
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print("Bye, see you later 👋")
        break

    elif choice == "2":
        expenses = data_input.input_data()

        total_result = calculate_tl.calculate_total(expenses)
        print("Total expenses:")
        print(total_result)

        storage.save_expences(expenses)
        print("Expenses saved successfully ✅")

    elif choice == "3":
        history = storage.load_expenses()
        print("History:")
        print(history)

    else:
        print("Invalid choice, try again ❌")