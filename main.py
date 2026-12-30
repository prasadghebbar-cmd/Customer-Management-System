
import tkinter as tk
from tkinter import ttk, messagebox
import database


# Main window
root = tk.Tk()
root.title("Customer Management System")
root.geometry("1150x700")
root.configure(bg="#f1f5f9")


# Colors
dark = "#1e293b"
blue = "#2563eb"
white = "#ffffff"


# Sidebar
sidebar = tk.Frame(root, bg=dark, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="CUSTOMER\nMANAGEMENT",
    font=("Arial", 17, "bold"),
    bg=dark,
    fg=white
).pack(pady=30)

tk.Label(
    sidebar,
    text="MANAGEMENT MENU",
    font=("Arial", 9, "bold"),
    bg=dark,
    fg="#94a3b8"
).pack(pady=10)


# Main area
content = tk.Frame(root, bg="#f1f5f9")
content.pack(side="right", fill="both", expand=True)

tk.Label(
    content,
    text="Customer Dashboard",
    font=("Arial", 24, "bold"),
    bg="#f1f5f9",
    fg=dark
).pack(anchor="w", padx=25, pady=(20, 5))

tk.Label(
    content,
    text="Manage your customer information",
    font=("Arial", 11),
    bg="#f1f5f9",
    fg="#64748b"
).pack(anchor="w", padx=25)


# Customer count card
card = tk.Frame(content, bg=white, width=230, height=90)
card.pack(anchor="w", padx=25, pady=20)
card.pack_propagate(False)

tk.Label(
    card,
    text="TOTAL CUSTOMERS",
    font=("Arial", 10, "bold"),
    bg=white,
    fg="#64748b"
).pack(pady=(12, 2))

count_label = tk.Label(
    card,
    text="0",
    font=("Arial", 24, "bold"),
    bg=white,
    fg=blue
)
count_label.pack()


# Form and table area
work_area = tk.Frame(content, bg="#f1f5f9")
work_area.pack(fill="both", expand=True, padx=25, pady=5)


# Customer form
form = tk.LabelFrame(
    work_area,
    text="Customer Information",
    font=("Arial", 12, "bold"),
    bg=white,
    fg=dark,
    padx=15,
    pady=15
)
form.pack(side="left", fill="y", padx=(0, 15))

tk.Label(form, text="Customer Name", bg=white).pack(anchor="w")
name_entry = tk.Entry(form, width=27, font=("Arial", 11))
name_entry.pack(pady=7)

tk.Label(form, text="Phone Number", bg=white).pack(anchor="w")
phone_entry = tk.Entry(form, width=27, font=("Arial", 11))
phone_entry.pack(pady=7)

tk.Label(form, text="Email", bg=white).pack(anchor="w")
email_entry = tk.Entry(form, width=27, font=("Arial", 11))
email_entry.pack(pady=7)

tk.Label(form, text="Address", bg=white).pack(anchor="w")
address_entry = tk.Entry(form, width=27, font=("Arial", 11))
address_entry.pack(pady=7)


# Clear form
def clear_form():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)


# Get form information
def get_form_data():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()

    if name == "" or phone == "":
        messagebox.showwarning(
            "Missing Information",
            "Please enter customer name and phone number."
        )
        return None

    return name, phone, email, address


# Refresh customer table and count
def refresh_customers():
    for item in customer_table.get_children():
        customer_table.delete(item)

    customers = database.view_customers()

    for customer in customers:
        customer_table.insert("", tk.END, values=customer)

    count_label.config(text=str(database.get_customer_count()))


# Add customer
def add_customer():
    data = get_form_data()

    if data is None:
        return

    database.add_customer(*data)

    messagebox.showinfo(
        "Success",
        "Customer added successfully!"
    )

    clear_form()
    refresh_customers()


# Update customer
def update_customer():
    selected = customer_table.selection()

    if not selected:
        messagebox.showwarning(
            "Select Customer",
            "Please select a customer from the table."
        )
        return

    data = get_form_data()

    if data is None:
        return

    customer_id = customer_table.item(selected[0])["values"][0]

    database.update_customer(customer_id, *data)

    messagebox.showinfo(
        "Success",
        "Customer updated successfully!"
    )

    clear_form()
    refresh_customers()


# Delete customer
def delete_customer():
    selected = customer_table.selection()

    if not selected:
        messagebox.showwarning(
            "Select Customer",
            "Please select a customer from the table."
        )
        return

    customer_id = customer_table.item(selected[0])["values"][0]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this customer?"
    )

    if confirm:
        database.delete_customer(customer_id)

        messagebox.showinfo(
            "Success",
            "Customer deleted successfully!"
        )

        clear_form()
        refresh_customers()


# Select customer from table
def select_customer(event):
    selected = customer_table.selection()

    if selected:
        values = customer_table.item(selected[0])["values"]

        clear_form()

        name_entry.insert(0, values[1])
        phone_entry.insert(0, values[2])
        email_entry.insert(0, values[3])
        address_entry.insert(0, values[4])


# Search customer
def search_customers():
    search_text = search_entry.get().strip()

    if search_text == "":
        refresh_customers()
        return

    for item in customer_table.get_children():
        customer_table.delete(item)

    customers = database.search_customer(search_text)

    for customer in customers:
        customer_table.insert("", tk.END, values=customer)

    if not customers:
        messagebox.showinfo(
            "Search Result",
            "No customer found."
        )


# Buttons
tk.Button(
    form,
    text="Add Customer",
    command=add_customer,
    bg=blue,
    fg=white,
    width=23,
    pady=7
).pack(pady=(15, 5))

tk.Button(
    form,
    text="Update Customer",
    command=update_customer,
    bg="#0f766e",
    fg=white,
    width=23,
    pady=7
).pack(pady=5)

tk.Button(
    form,
    text="Delete Customer",
    command=delete_customer,
    bg="#dc2626",
    fg=white,
    width=23,
    pady=7
).pack(pady=5)

tk.Button(
    form,
    text="Clear Form",
    command=clear_form,
    bg="#64748b",
    fg=white,
    width=23,
    pady=7
).pack(pady=5)


# Customer table section
table_area = tk.LabelFrame(
    work_area,
    text="Customer Records",
    font=("Arial", 12, "bold"),
    bg=white,
    fg=dark,
    padx=10,
    pady=10
)
table_area.pack(side="right", fill="both", expand=True)

# Search area
search_frame = tk.Frame(table_area, bg=white)
search_frame.pack(fill="x", pady=10)

search_entry = tk.Entry(
    search_frame,
    font=("Arial", 11),
    width=25
)
search_entry.pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Search",
    command=search_customers,
    bg=blue,
    fg=white
).pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Show All",
    command=refresh_customers,
    bg="#64748b",
    fg=white
).pack(side="left", padx=5)


# Table
columns = ("ID", "Name", "Phone", "Email", "Address")

customer_table = ttk.Treeview(
    table_area,
    columns=columns,
    show="headings"
)

for column in columns:
    customer_table.heading(column, text=column)
    customer_table.column(column, width=100)

customer_table.column("ID", width=40)
customer_table.column("Name", width=120)
customer_table.column("Phone", width=100)
customer_table.column("Email", width=150)
customer_table.column("Address", width=120)

customer_table.pack(fill="both", expand=True)

customer_table.bind(
    "<<TreeviewSelect>>",
    select_customer
)


# Start application
refresh_customers()

root.mainloop()
