
import sqlite3

# Connect to database
def connect():
    con = sqlite3.connect("customers.db")
    return con


# Create customer table
def create_table():
    con = connect()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            address TEXT
        )
    """)

    con.commit()
    con.close()


# Add customer
def add_customer(name, phone, email, address):
    con = connect()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO customers (name, phone, email, address)
        VALUES (?, ?, ?, ?)
    """, (name, phone, email, address))

    con.commit()
    con.close()


# View all customers
def view_customers():
    con = connect()
    cur = con.cursor()

    cur.execute("SELECT * FROM customers ORDER BY id DESC")
    customers = cur.fetchall()

    con.close()
    return customers


# Search customer
def search_customer(search):
    con = connect()
    cur = con.cursor()

    cur.execute("""
        SELECT * FROM customers
        WHERE name LIKE ? OR phone LIKE ? OR email LIKE ?
        ORDER BY id DESC
    """, ('%' + search + '%', '%' + search + '%',
          '%' + search + '%'))

    customers = cur.fetchall()

    con.close()
    return customers


# Update customer
def update_customer(customer_id, name, phone, email, address):
    con = connect()
    cur = con.cursor()

    cur.execute("""
        UPDATE customers
        SET name=?, phone=?, email=?, address=?
        WHERE id=?
    """, (name, phone, email, address, customer_id))

    con.commit()
    con.close()


# Delete customer
def delete_customer(customer_id):
    con = connect()
    cur = con.cursor()

    cur.execute("DELETE FROM customers WHERE id=?", (customer_id,))

    con.commit()
    con.close()


# Count customers
def get_customer_count():
    con = connect()
    cur = con.cursor()

    cur.execute("SELECT COUNT(*) FROM customers")
    count = cur.fetchone()[0]

    con.close()
    return count


# Create table when program starts
create_table()
