import tkinter as tk
from tkinter import messagebox, simpledialog

contacts = []

def add_contact():
    name = name_var.get().strip()
    phone = phone_var.get().strip()
    email = email_var.get().strip()
    address = address_var.get().strip()

    if not name or not phone:
        messagebox.showerror("Error", "Name and Phone are required!")
        return

    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    messagebox.showinfo("Success", f"Contact '{name}' added!")
    clear_entries()
    refresh_listbox()

def refresh_listbox():
    contact_list.delete(0, tk.END)
    for contact in contacts:
        contact_list.insert(tk.END, f"{contact['name']} - {contact['phone']}")

def clear_entries():
    name_var.set("")
    phone_var.set("")
    email_var.set("")
    address_var.set("")

def search_contact():
    keyword = simpledialog.askstring("Search", "Enter name or phone number:")
    if not keyword:
        return
    results = [c for c in contacts if keyword.lower() in c['name'].lower() or keyword in c['phone']]
    if results:
        result_text = "\n".join([f"{c['name']} - {c['phone']}" for c in results])
        messagebox.showinfo("Search Results", result_text)
    else:
        messagebox.showinfo("Search Results", "No contact found.")

def update_contact():
    selected = contact_list.curselection()
    if not selected:
        messagebox.showerror("Error", "Select a contact to update!")
        return

    index = selected[0]
    contact = contacts[index]

    name = simpledialog.askstring("Update Name", "Enter new name:", initialvalue=contact['name']) or contact['name']
    phone = simpledialog.askstring("Update Phone", "Enter new phone:", initialvalue=contact['phone']) or contact['phone']
    email = simpledialog.askstring("Update Email", "Enter new email:", initialvalue=contact['email']) or contact['email']
    address = simpledialog.askstring("Update Address", "Enter new address:", initialvalue=contact['address']) or contact['address']

    contacts[index] = {"name": name, "phone": phone, "email": email, "address": address}
    messagebox.showinfo("Success", "Contact updated!")
    refresh_listbox()

def delete_contact():
    selected = contact_list.curselection()
    if not selected:
        messagebox.showerror("Error", "Select a contact to delete!")
        return
    index = selected[0]
    confirm = messagebox.askyesno("Confirm Delete", f"Delete '{contacts[index]['name']}'?")
    if confirm:
        contacts.pop(index)
        refresh_listbox()

# --- UI Setup ---
root = tk.Tk()
root.title("Contact Book")
root.geometry("800x500")

name_var = tk.StringVar()
phone_var = tk.StringVar()
email_var = tk.StringVar()
address_var = tk.StringVar()

tk.Label(root, text="Name:").pack()
tk.Entry(root, textvariable=name_var).pack()

tk.Label(root, text="Phone:").pack()
tk.Entry(root, textvariable=phone_var).pack()

tk.Label(root, text="Email:").pack()
tk.Entry(root, textvariable=email_var).pack()

tk.Label(root, text="Address:").pack()
tk.Entry(root, textvariable=address_var).pack()

tk.Button(root, text="Add Contact", command=add_contact).pack(pady=5)
tk.Button(root, text="Search Contact", command=search_contact).pack(pady=5)
tk.Button(root, text="Update Contact", command=update_contact).pack(pady=5)
tk.Button(root, text="Delete Contact", command=delete_contact).pack(pady=5)

contact_list = tk.Listbox(root)
contact_list.pack(fill=tk.BOTH, expand=True, pady=10)

refresh_listbox()

root.mainloop()
