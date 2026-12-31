
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "admin123":
        messagebox.showinfo("Success", "Login successful!")

        root.destroy()
        subprocess.Popen([sys.executable, "main.py"])

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid username or password!"
        )


root = tk.Tk()
root.title("Admin Login")
root.geometry("400x350")
root.configure(bg="#1e293b")
root.resizable(False, False)

tk.Label(
    root,
    text="CUSTOMER MANAGEMENT",
    font=("Arial", 17, "bold"),
    bg="#1e293b",
    fg="white"
).pack(pady=30)

tk.Label(
    root,
    text="Admin Login",
    font=("Arial", 14),
    bg="#1e293b",
    fg="white"
).pack(pady=10)

tk.Label(
    root,
    text="Username",
    bg="#1e293b",
    fg="white"
).pack()

username_entry = tk.Entry(root, font=("Arial", 12))
username_entry.pack(pady=7)

tk.Label(
    root,
    text="Password",
    bg="#1e293b",
    fg="white"
).pack()

password_entry = tk.Entry(
    root,
    font=("Arial", 12),
    show="*"
)
password_entry.pack(pady=7)

tk.Button(
    root,
    text="LOGIN",
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    width=20,
    command=login
).pack(pady=20)

root.mainloop()
