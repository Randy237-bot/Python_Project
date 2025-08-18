import tkinter as tk
from tkinter import messagebox, Toplevel, scrolledtext
import csv
import os


def save_contact():
    name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()

    if not name or not email or not phone:
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    file_exists = os.path.isfile("contacts.csv")

    with open("contacts.csv", mode="a", newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Email", "Phone"])
        writer.writerow([name, email, phone])

    messagebox.showinfo("Success", "Contact saved successfully!")
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_phone.delete(0, tk.END)


def view_contacts():
    if not os.path.isfile("contacts.csv"):
        messagebox.showinfo("No Contacts", "No contacts have been saved yet.")
        return

    view_win = Toplevel(root)
    view_win.title("Saved Contacts")
    view_win.geometry("400x300")

    text_area = scrolledtext.ScrolledText(view_win, wrap=tk.WORD, width=50, height=15)
    text_area.pack(padx=10, pady=10)

    with open("contacts.csv", mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            text_area.insert(tk.END, ", ".join(row) + "\n")

    text_area.config(state=tk.DISABLED)  


root = tk.Tk()
root.title("Contact Form")
root.geometry("300x300")

tk.Label(root, text="Name:").pack(pady=5)
entry_name = tk.Entry(root, width=30)
entry_name.pack()

tk.Label(root, text="Email:").pack(pady=5)
entry_email = tk.Entry(root, width=30)
entry_email.pack()

tk.Label(root, text="Phone:").pack(pady=5)
entry_phone = tk.Entry(root, width=30)
entry_phone.pack()


tk.Button(root, text="Save Contact", command=save_contact).pack(pady=10)
tk.Button(root, text="View Contacts", command=view_contacts).pack(pady=5)


root.mainloop()