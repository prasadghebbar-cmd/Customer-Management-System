
import tkinter as tk
from tkinter import ttk, messagebox
import database
import purchase
import sales_report
import export_csv

# Main window
root = tk.Tk()
root.title("Customer Management System")
root.geometry("1150x700")
root.minsize(1000, 600)
root.configure(bg="#F5F1E8")

# Colours
cream = "#F5F1E8"
green = "#66745B"
dark = "#343A32"
white = "#FFFFFF"
beige = "#E8E0D3"
brown = "#A66B4F"
grey = "#77776E"

# Sidebar
sidebar = tk.Frame(root, bg=green, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="CUSTOMER\nMANAGEMENT",
    font=("Arial", 17, "bold"),
    bg=green,
    fg=white
).pack(pady=35)

tk.Label(
    sidebar,
    text="MANAGEMENT MENU",
    font=("Arial", 9, "bold"),
    bg=green,
    fg="#E2E7DC"
).pack(pady=10)

tk.Label(
    sidebar,
    text="Customer Records\n\nPurchase History\n\nSales Report\n\nExport Data",
    font=("Arial", 11),
    bg=green,
    fg=white,
    justify="left"
).pack(pady=20, padx=20, anchor="w")

# Main content
content = tk.Frame(root, bg=cream)
content.pack(side="right", fill="both", expand=True)

tk.Label(
    content,
    text="Customer Dashboard",
    font=("Arial", 24, "bold"),
    bg=cream,
    fg=dark
).pack(anchor="w", padx=25, pady=(20, 5))

tk.Label(
    content,
    text="Manage your customer information",
    font=("Arial", 11),
    bg=cream,
    fg=grey
).pack(anchor="w", padx=25)

# Customer count card
card = tk.Frame(content, bg=white, width=230, height=85)
card.pack(anchor="w", padx=25, pady=15)
card.pack_propagate(False)

tk.Label(
    card,
    text="TOTAL CUSTOMERS",
    font=("Arial", 10, "bold"),
    bg=white,
    fg=grey
).pack(pady=(10, 2))

count_label = tk.Label(
    card,
    text="0",
    font=("Arial", 25, "bold"),
    bg=white,
    fg=green
)
count_label.pack()

# Work area
work_area = tk.Frame(content, bg=cream)
work_area.pack(fill="both", expand=True, padx=25, pady=5)

# Customer form
form = tk.LabelFrame(
    work_area,
    text="Customer Information",
    font=("Arial", 12, "bold"),
    bg=white,
    fg=dark,
    padx=15,
    pady=12
)
form.pack(side="left", fill="y", padx=(0, 15))

tk.Label(form, text="Customer Name", bg=white, fg=dark).pack(anchor="w")
name_entry = tk.Entry(form, width=27, font=("Arial", 11))
name_entry.pack(pady=6)

tk.Label(form, text="Phone Number", bg=white, fg=dark).pack(anchor="w")
phone_entry = tk.Entry(form, width=27, font=("Arial", 11))
phone_entry.pack(pady=6)

tk.Label(form, text="Email", bg=white, fg=dark).pack(anchor="w")
email_entry = tk.Entry(form, width=27, font=("Arial", 11))
email_entry.pack(pady=6)

tk.Label(form, text="Address", bg=white, fg=dark).pack(anchor="w")
address_entry = tk.Entry(form, width=27, font=("Arial", 11))
address_entry.pack(pady=6)


def clear_form():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)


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


def refresh_customers():
    for item in customer_table.get_children():
        customer_table.delete(item)

    customers = database.view_customers()

    for customer in customers:
        customer_table.insert("", tk.END, values=customer)

    count_label.config(text=str(database.get_customer_count()))


def add_customer():
    data = get_form_data()

    if data is None:
        return

    database.add_customer(*data)
    messagebox.showinfo("Success", "Customer added successfully!")

    clear_form()
    refresh_customers()


def update_customer():
    selected = customer_table.selection()

    if not selected:
        messagebox.showwarning(
            "Select Customer",
            "Please select a customer."
        )
        return

    data = get_form_data()

    if data is None:
        return

    customer_id = customer_table.item(selected[0])["values"][0]

    database.update_customer(customer_id, *data)
    messagebox.showinfo("Success", "Customer updated successfully!")

    clear_form()
    refresh_customers()


def delete_customer():
    selected = customer_table.selection()

    if not selected:
        messagebox.showwarning(
            "Select Customer",
            "Please select a customer."
        )
        return

    customer_id = customer_table.item(selected[0])["values"][0]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this customer?"
    )

    if confirm:
        database.delete_customer(customer_id)
        messagebox.showinfo("Success", "Customer deleted successfully!")

        clear_form()
        refresh_customers()


def select_customer(event):
    selected = customer_table.selection()

    if selected:
        values = customer_table.item(selected[0])["values"]

        clear_form()
        name_entry.insert(0, values[1])
        phone_entry.insert(0, values[2])
        email_entry.insert(0, values[3])
        address_entry.insert(0, values[4])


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
        messagebox.showinfo("Search Result", "No customer found.")


# Extra features
def open_purchase():
    purchase.open_purchase_window()


def open_sales():
    sales_report.open_sales_report()


def export_data():
    export_csv.export_customers()


# Customer buttons
tk.Button(
    form,
    text="Add Customer",
    command=add_customer,
    bg=green,
    fg=white,
    width=23,
    pady=7,
    relief="flat"
).pack(pady=(12, 5))

tk.Button(
    form,
    text="Update Customer",
    command=update_customer,
    bg="#8A9879",
    fg=white,
    width=23,
    pady=7,
    relief="flat"
).pack(pady=5)

tk.Button(
    form,
    text="Delete Customer",
    command=delete_customer,
    bg=brown,
    fg=white,
    width=23,
    pady=7,
    relief="flat"
).pack(pady=5)

tk.Button(
    form,
    text="Clear Form",
    command=clear_form,
    bg=grey,
    fg=white,
    width=23,
    pady=7,
    relief="flat"
).pack(pady=5)

# Customer records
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
    bg=green,
    fg=white,
    relief="flat",
    padx=12
).pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Show All",
    command=refresh_customers,
    bg=grey,
    fg=white,
    relief="flat",
    padx=12
).pack(side="left", padx=5)

# Table design
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=white,
    foreground=dark,
    rowheight=30,
    fieldbackground=white,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=beige,
    foreground=dark,
    font=("Arial", 10, "bold")
)

style.map(
    "Treeview",
    background=[("selected", green)],
    foreground=[("selected", white)]
)

columns = ("ID", "Name", "Phone", "Email", "Address")

customer_table = ttk.Treeview(
    table_area,
    columns=columns,
    show="headings"
)

for column in columns:
    customer_table.heading(column, text=column)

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

# Extra feature buttons
extra_frame = tk.Frame(content, bg=cream)
extra_frame.pack(anchor="w", padx=25, pady=8)

tk.Button(
    extra_frame,
    text="Purchase History",
    command=open_purchase,
    bg=green,
    fg=white,
    padx=12,
    pady=7,
    relief="flat"
).pack(side="left", padx=5)

tk.Button(
    extra_frame,
    text="Sales Report",
    command=open_sales,
    bg=green,
    fg=white,
    padx=12,
    pady=7,
    relief="flat"
).pack(side="left", padx=5)

tk.Button(
    extra_frame,
    text="Export Customers",
    command=export_data,
    bg=brown,
    fg=white,
    padx=12,
    pady=7,
    relief="flat"
).pack(side="left", padx=5)

# Start application
refresh_customers()
root.mainloop()
