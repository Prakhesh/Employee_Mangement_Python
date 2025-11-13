import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# ------------------ DATABASE CONNECTION ------------------
def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Pr@khu7440",  # 🔹 Change this
            database="company_db"            # 🔹 Change if needed
        )
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return None


# ------------------ ADD EMPLOYEE ------------------
def add_employee():
    name = entry_name.get()
    age = entry_age.get()
    position = entry_position.get()
    salary = entry_salary.get()

    if name == "" or age == "" or position == "" or salary == "":
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO employees (name, age, position, salary) VALUES (%s, %s, %s, %s)",
            (name, age, position, salary)
        )
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Employee added successfully!")
        display_employees()
        clear_fields()


# ------------------ REMOVE EMPLOYEE ------------------
def remove_employee():
    emp_id = entry_id.get()
    if emp_id == "":
        messagebox.showwarning("Input Error", "Please enter Employee ID to remove!")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM employees WHERE id = %s", (emp_id,))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Employee removed successfully!")
        display_employees()
        clear_fields()


# ------------------ PROMOTE EMPLOYEE ------------------
def promote_employee():
    emp_id = entry_id.get()
    new_position = entry_position.get()
    new_salary = entry_salary.get()

    if emp_id == "" or new_position == "" or new_salary == "":
        messagebox.showwarning("Input Error", "Please fill ID, new position and salary!")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE employees SET position=%s, salary=%s WHERE id=%s",
            (new_position, new_salary, emp_id)
        )
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Employee promoted successfully!")
        display_employees()
        clear_fields()


# ------------------ DISPLAY EMPLOYEES ------------------
def display_employees():
    for row in tree.get_children():
        tree.delete(row)

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()
        for row in rows:
            tree.insert("", tk.END, values=row)
        conn.close()


# ------------------ CLEAR INPUT FIELDS ------------------
def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_position.delete(0, tk.END)
    entry_salary.delete(0, tk.END)


# ------------------ GUI SETUP ------------------
root = tk.Tk()
root.title("Employee Management System")
root.geometry("800x600")
root.configure(bg="#E8F0FE")

# Labels and Entries
tk.Label(root, text="Employee ID", bg="#E8F0FE").grid(row=0, column=0, padx=10, pady=5)
entry_id = tk.Entry(root)
entry_id.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Name", bg="#E8F0FE").grid(row=1, column=0, padx=10, pady=5)
entry_name = tk.Entry(root)
entry_name.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Age", bg="#E8F0FE").grid(row=2, column=0, padx=10, pady=5)
entry_age = tk.Entry(root)
entry_age.grid(row=2, column=1, padx=10, pady=5)

tk.Label(root, text="Position", bg="#E8F0FE").grid(row=3, column=0, padx=10, pady=5)
entry_position = tk.Entry(root)
entry_position.grid(row=3, column=1, padx=10, pady=5)

tk.Label(root, text="Salary", bg="#E8F0FE").grid(row=4, column=0, padx=10, pady=5)
entry_salary = tk.Entry(root)
entry_salary.grid(row=4, column=1, padx=10, pady=5)

# Buttons
tk.Button(root, text="Add Employee", command=add_employee, bg="#4CAF50", fg="white").grid(row=5, column=0, padx=10, pady=10)
tk.Button(root, text="Remove Employee", command=remove_employee, bg="#F44336", fg="white").grid(row=5, column=1, padx=10, pady=10)
tk.Button(root, text="Promote Employee", command=promote_employee, bg="#FF9800", fg="white").grid(row=6, column=0, padx=10, pady=10)
tk.Button(root, text="Display Employees", command=display_employees, bg="#2196F3", fg="white").grid(row=6, column=1, padx=10, pady=10)

# Treeview for displaying employees
columns = ("ID", "Name", "Age", "Position", "Salary")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
tree.grid(row=7, column=0, columnspan=4, padx=10, pady=10)

display_employees()

root.mainloop()



