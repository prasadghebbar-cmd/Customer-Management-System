
import tkinter as tk
from tkinter import ttk, messagebox
import database


def open_purchase_window():

    window = tk.Toplevel()
    window.title("Customer Purchase History")
    window.geometry("750x500")
    window.configure(bg="#f1f5f9")

    tk.Label(
        window,
        text="Customer Purchase History",
        font=("Arial", 20, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    ).pack(pady=20)

    form = tk.Frame(window, bg="white", padx=20, pady=15)
    form.pack(pady=10)

    tk.Label(form, text="Customer ID", bg="white").grid(
        row=0, column=0, padx=10, pady=8
    )

    customer_entry = tk.Entry(form)
    customer_entry.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(form, text="Product Name", bg="white").grid(
        row=1, column=0, padx=10, pady=8
    )

    product_entry = tk.Entry(form)
    product_entry.grid(row=1, column=1, padx=10, pady=8)

    tk.Label(form, text="Amount (₹)", bg="white").grid(
        row=2, column=0, padx=10, pady=8
    )

    amount_entry = tk.Entry(form)
    amount_entry.grid(row=2, column=1, padx=10, pady=8)

    columns = ("ID", "Customer ID", "Product", "Amount", "Date")

    table = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=10
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=120)

    table.pack(fill="both", expand=True, padx=20, pady=15)

    def refresh():
        for item in table.get_children():
            table.delete(item)

        con = database.connect()
        cur = con.cursor()

        cur.execute("SELECT * FROM purchases ORDER BY purchase_id DESC")

        for record in cur.fetchall():
            table.insert("", tk.END, values=record)

        con.close()

    def add_purchase():
        customer_id = customer_entry.get().strip()
        product = product_entry.get().strip()
        amount = amount_entry.get().strip()

        if not customer_id or not product or not amount:
            messagebox.showwarning(
                "Missing Information",
                "Please fill all fields."
            )
            return

        try:
            customer_id = int(customer_id)
            amount = float(amount)

            if amount <= 0:
                messagebox.showwarning(
                    "Invalid Amount",
                    "Amount must be greater than zero."
                )
                return

            con = database.connect()
            cur = con.cursor()

            cur.execute(
                "SELECT id FROM customers WHERE id = ?",
                (customer_id,)
            )

            if cur.fetchone() is None:
                con.close()
                messagebox.showerror(
                    "Customer Not Found",
                    "Enter a valid customer ID."
                )
                return

            cur.execute("""
                INSERT INTO purchases
                (customer_id, product, amount)
                VALUES (?, ?, ?)
            """, (customer_id, product, amount))

            con.commit()
            con.close()

            messagebox.showinfo(
                "Success",
                "Purchase added successfully!"
            )

            customer_entry.delete(0, tk.END)
            product_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)

            refresh()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid customer ID and amount."
            )

    tk.Button(
        form,
        text="Add Purchase",
        command=add_purchase,
        bg="#2563eb",
        fg="white",
        padx=15
    ).grid(row=3, column=0, columnspan=2, pady=10)

    refresh()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    open_purchase_window()
    root.mainloop()
