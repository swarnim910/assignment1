# ============================================================
#        Employee Management System (EMS)
# ============================================================

#  Step 1: Initialize employee data storage 
employees = {
    101: {"name": "Satya",   "age": 27, "department": "HR",          "salary": 50000},
    102: {"name": "Priya",   "age": 31, "department": "Engineering",  "salary": 85000},
    103: {"name": "Rahul",   "age": 24, "department": "Marketing",    "salary": 42000},
    104: {"name": "Ananya",  "age": 35, "department": "Finance",      "salary": 72000},
    105: {"name": "Vikram",  "age": 29, "department": "Operations",   "salary": 55000},
}


#  Step 3: Add Employee 
def add_employee():
    """Prompts the user for details and adds a new employee to the dictionary."""
    print("\n" + "=" * 50)
    print("           ADD NEW EMPLOYEE")
    print("=" * 50)

    # Get and validate Employee ID (must be unique)
    while True:
        try:
            emp_id = int(input("Enter Employee ID       : "))
            if emp_id <= 0:
                print("  [!] Employee ID must be a positive number. Try again.")
            elif emp_id in employees:
                print(f"  [!] ID {emp_id} already exists. Please enter a unique ID.")
            else:
                break
        except ValueError:
            print("  [!] Invalid input. Please enter a numeric ID.")

    # Get Employee Name
    while True:
        name = input("Enter Employee Name     : ").strip()
        if name:
            break
        print("  [!] Name cannot be empty.")

    # Get Employee Age
    while True:
        try:
            age = int(input("Enter Employee Age      : "))
            if 18 <= age <= 80:
                break
            print("  [!] Age must be between 18 and 80.")
        except ValueError:
            print("  [!] Invalid input. Please enter a numeric age.")

    # Get Employee Department
    while True:
        department = input("Enter Employee Department: ").strip()
        if department:
            break
        print("  [!] Department cannot be empty.")

    # Get Employee Salary
    while True:
        try:
            salary = float(input("Enter Monthly Salary (₹): "))
            if salary >= 0:
                break
            print("  [!] Salary cannot be negative.")
        except ValueError:
            print("  [!] Invalid input. Please enter a numeric salary.")

    # Store in dictionary
    employees[emp_id] = {
        "name": name,
        "age": age,
        "department": department,
        "salary": salary,
    }

    print(f"\n  ✓ Employee '{name}' (ID: {emp_id}) added successfully!")


#  Step 4: View All Employees 
def view_employees():
    """Displays all employees in a formatted table."""
    print("\n" + "=" * 75)
    print("                        ALL EMPLOYEES")
    print("=" * 75)

    if not employees:
        print("  No employees available.")
        print("=" * 75)
        return

    # Table header
    print(f"  {'ID':<8} {'Name':<20} {'Age':<6} {'Department':<18} {'Salary (₹/mo)'}")
    print("  " + "-" * 71)

    # Table rows
    for emp_id, details in employees.items():
        print(
            f"  {emp_id:<8} "
            f"{details['name']:<20} "
            f"{details['age']:<6} "
            f"{details['department']:<18} "
            f"₹{details['salary']:,.0f}"
        )

    print("=" * 75)
    print(f"  Total Employees: {len(employees)}")
    print("=" * 75)


#  Step 5: Search for an Employee by ID 
def search_employee():
    """Searches for an employee by their ID and displays their details."""
    print("\n" + "=" * 50)
    print("           SEARCH EMPLOYEE")
    print("=" * 50)

    while True:
        try:
            emp_id = int(input("Enter Employee ID to search: "))
            break
        except ValueError:
            print("  [!] Invalid input. Please enter a numeric ID.")

    if emp_id in employees:
        e = employees[emp_id]
        print(f"\n   Employee Found ")
        print(f"  ID         : {emp_id}")
        print(f"  Name       : {e['name']}")
        print(f"  Age        : {e['age']} years")
        print(f"  Department : {e['department']}")
        print(f"  Salary     : ₹{e['salary']:,.0f} / month")
        print(f"  Annual CTC : ₹{e['salary'] * 12:,.0f}")
        print("  " + "-" * 38)
    else:
        print(f"\n  Employee not found. No record for ID: {emp_id}")


#  Step 2 & 6: Main Menu 
def main_menu():
    """Displays the main menu and routes to the appropriate function."""
    print("\n" + "=" * 50)
    print("    EMPLOYEE MANAGEMENT SYSTEM (EMS)")
    print("=" * 50)

    while True:
        print("\n  1. Add Employee")
        print("  2. View All Employees")
        print("  3. Search for Employee")
        print("  4. Exit")
        print()

        choice = input("  Enter your choice (1-4): ").strip()

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            print("\n  Thank you for using the Employee Management System. Goodbye!\n")
            break
        else:
            print("  [!] Invalid choice. Please enter a number between 1 and 4.")


#  Entry Point 
if __name__ == "__main__":
    main_menu()
