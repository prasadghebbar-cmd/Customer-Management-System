
import tkinter as tk
from tkinter import ttk
import database


def open_sales_report():
    window = tk.Tk()
    window.title("Sales Report")
    window.geometry("750x500")
    window.configure(bg="white")

    tk.Label(
        window,
        text="SALES REPORT",
        font=("Arial", 22, "bold"),
        bg="white"
    ).pack(pady=20)

    total_purchases, total_sales = database.get_sales_report()

    tk.Label(
        window,
        text=f"Total Purchases: {total_purchases}",
        font=("Arial", 14),
        bg="white"
    ).pack(pady=10)

    tk.Label(
        window,
        text=f"Total Sales: ₹{total_sales:.2f}",
        font=("Arial", 14, "bold"),
        fg="green",
        bg="white"
    ).pack(pady=10)

    table = ttk.Treeview(
        window,
        columns=("ID", "Customer ID", "Product", "Amount", "Date"),
        show="headings"
    )

    for column in ("ID", "Customer ID", "Product", "Amount", "Date"):
        table.heading(column, text=column)
        table.column(column, width=130)

    table.pack(fill="both", expand=True, padx=15, pady=20)

    conn = database.connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT purchase_id, customer_id, product, amount, purchase_date
        FROM purchases
        ORDER BY purchase_id DESC
    """)

    for purchase in cursor.fetchall():
        table.insert("", "end", values=purchase)

    conn.close()

    window.mainloop()


if __name__ == "__main__":
    open_sales_report()
