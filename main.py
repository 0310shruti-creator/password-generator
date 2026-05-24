import random
import string
import tkinter as tk
from tkinter import messagebox

# Generate Password Function
def generate_password():
    length = int(length_entry.get())

    characters = ""

    if uppercase_var.get():
        characters += string.ascii_uppercase

    if lowercase_var.get():
        characters += string.ascii_lowercase

    if numbers_var.get():
        characters += string.digits

    if symbols_var.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showwarning("Warning", "Select at least one option")
        return

    password = "".join(random.choice(characters) for _ in range(length))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# Copy Password
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard")

# GUI Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x400")
root.config(bg="#1e1e2f")

title = tk.Label(root, text="Password Generator", font=("Arial", 18, "bold"), bg="#1e1e2f", fg="white")
title.pack(pady=20)

password_entry = tk.Entry(root, font=("Arial", 14), width=25)
password_entry.pack(pady=10)

copy_btn = tk.Button(root, text="Copy Password", command=copy_password, bg="#4CAF50", fg="white")
copy_btn.pack(pady=5)

length_label = tk.Label(root, text="Password Length", bg="#1e1e2f", fg="white")
length_label.pack()

length_entry = tk.Entry(root)
length_entry.insert(0, "12")
length_entry.pack(pady=5)

uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Uppercase Letters", variable=uppercase_var, bg="#1e1e2f", fg="white", selectcolor="#1e1e2f").pack()
tk.Checkbutton(root, text="Lowercase Letters", variable=lowercase_var, bg="#1e1e2f", fg="white", selectcolor="#1e1e2f").pack()
tk.Checkbutton(root, text="Numbers", variable=numbers_var, bg="#1e1e2f", fg="white", selectcolor="#1e1e2f").pack()
tk.Checkbutton(root, text="Special Characters", variable=symbols_var, bg="#1e1e2f", fg="white", selectcolor="#1e1e2f").pack()

generate_btn = tk.Button(root, text="Generate Password", command=generate_password,
                         bg="#2196F3", fg="white", font=("Arial", 12, "bold"))
generate_btn.pack(pady=20)

root.mainloop()