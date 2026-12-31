
import csv
import database
from tkinter import messagebox


def export_customers():

    customers = database.view_customers()

    if not customers:
        messagebox.showwarning("Warning", "No customer data found")
        return

    with open("customers_export.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Customer ID",
            "Name",
            "Phone",
            "Email",
            "Address"
        ])

        writer.writerows(customers)

    messagebox.showinfo(
        "Success",
        "Customer data exported successfully!"
    )


if __name__ == "__main__":
    export_customers()
