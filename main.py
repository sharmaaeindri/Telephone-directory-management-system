import tkinter as tk
from tkinter import messagebox, ttk

# Global variables
MAX_CONTACTS = 100
Contacts_lst = []
num_contacts = 0

def validate_telephone(telephone):
    """Validate telephone number (10 digits)"""
    return telephone.isdigit() and len(telephone) == 10

def add_contact():
    """Add a new contact to the directory"""
    global num_contacts
    
    if num_contacts >= MAX_CONTACTS:
        messagebox.showwarning("Directory Full", "Directory is full! Cannot add more contacts.")
        return
    
    name = name_entry.get().strip()
    telephone = phone_entry.get().strip()
    address = address_entry.get().strip()
    relation = relation_entry.get().strip()
    
    if not name:
        messagebox.showerror("Error", "Name cannot be empty!")
        return
    
    if not validate_telephone(telephone):
        messagebox.showerror("Error", "Invalid telephone number! Must be 10 digits.")
        return
    
    if not address:
        messagebox.showerror("Error", "Address cannot be empty!")
        return
    
    if not relation:
        messagebox.showerror("Error", "Relation cannot be empty!")
        return
    
    contact = {
        "name": name,
        "telephone": telephone,
        "address": address,
        "relation": relation
    }
    
    Contacts_lst.append(contact)
    num_contacts += 1
    
    messagebox.showinfo("Success", "Contact added successfully!")
    clear_entries()
    refresh_contact_list()

def show_contacts():
    """Display all contacts in the listbox"""
    contact_listbox.delete(0, tk.END)
    
    if num_contacts == 0:
        contact_listbox.insert(tk.END, "NO CONTACTS FOUND")
        return
    
    for i, contact in enumerate(Contacts_lst, 1):
        display_text = f"{i}. {contact['name']} | {contact['telephone']} | {contact['relation']}"
        contact_listbox.insert(tk.END, display_text)

def refresh_contact_list():
    """Refresh the contact list display"""
    show_contacts()
    update_contact_count()

def update_contact_count():
    """Update the contact count label"""
    count_label.config(text=f"Total Contacts: {num_contacts}/{MAX_CONTACTS}")

def view_contact_details():
    """View full details of selected contact"""
    selection = contact_listbox.curselection()
    
    if not selection:
        messagebox.showwarning("No Selection", "Please select a contact to view details!")
        return
    
    index = selection[0]
    
    if num_contacts == 0 or index >= len(Contacts_lst):
        return
    
    contact = Contacts_lst[index]
    details = f"Name: {contact['name']}\n"
    details += f"Telephone: {contact['telephone']}\n"
    details += f"Address: {contact['address']}\n"
    details += f"Relation: {contact['relation']}"
    
    messagebox.showinfo("Contact Details", details)

def update_contact():
    """Update selected contact"""
    selection = contact_listbox.curselection()
    
    if not selection:
        messagebox.showwarning("No Selection", "Please select a contact to update!")
        return
    
    if num_contacts == 0:
        messagebox.showwarning("Empty", "NO CONTACTS FOUND")
        return
    
    index = selection[0]
    contact = Contacts_lst[index]
    
    # Create update window
    update_window = tk.Toplevel(root)
    update_window.title("Update Contact")
    update_window.geometry("400x300")
    update_window.configure(bg="#2C3E50")
    
    # Labels and entries
    tk.Label(update_window, text=f"Updating: {contact['name']}", 
             font=("Arial", 14, "bold"), bg="#2C3E50", fg="white").pack(pady=10)
    
    frame = tk.Frame(update_window, bg="#2C3E50")
    frame.pack(pady=10, padx=20)
    
    tk.Label(frame, text="New Telephone:", bg="#2C3E50", fg="white").grid(row=0, column=0, sticky="w", pady=5)
    new_phone = tk.Entry(frame, width=30)
    new_phone.insert(0, contact['telephone'])
    new_phone.grid(row=0, column=1, pady=5)
    
    tk.Label(frame, text="New Address:", bg="#2C3E50", fg="white").grid(row=1, column=0, sticky="w", pady=5)
    new_addr = tk.Entry(frame, width=30)
    new_addr.insert(0, contact['address'])
    new_addr.grid(row=1, column=1, pady=5)
    
    tk.Label(frame, text="New Relation:", bg="#2C3E50", fg="white").grid(row=2, column=0, sticky="w", pady=5)
    new_rel = tk.Entry(frame, width=30)
    new_rel.insert(0, contact['relation'])
    new_rel.grid(row=2, column=1, pady=5)
    
    def save_update():
        telephone = new_phone.get().strip()
        address = new_addr.get().strip()
        relation = new_rel.get().strip()
        
        if not validate_telephone(telephone):
            messagebox.showerror("Error", "Invalid telephone number!")
            return
        
        contact['telephone'] = telephone
        contact['address'] = address
        contact['relation'] = relation
        
        messagebox.showinfo("Success", "CONTACT UPDATED SUCCESSFULLY!")
        update_window.destroy()
        refresh_contact_list()
    
    tk.Button(update_window, text="Save Changes", command=save_update,
              bg="#27AE60", fg="white", font=("Arial", 11, "bold"),
              cursor="hand2").pack(pady=20)

def delete_contact():
    """Delete selected contact"""
    global num_contacts
    
    selection = contact_listbox.curselection()
    
    if not selection:
        messagebox.showwarning("No Selection", "Please select a contact to delete!")
        return
    
    if num_contacts == 0:
        messagebox.showwarning("Empty", "NO CONTACTS FOUND")
        return
    
    index = selection[0]
    contact = Contacts_lst[index]
    
    confirm = messagebox.askyesno("Confirm Delete", 
                                   f"Are you sure you want to delete {contact['name']}?")
    
    if confirm:
        Contacts_lst.pop(index)
        num_contacts -= 1
        messagebox.showinfo("Success", "Contact deleted successfully!")
        refresh_contact_list()

def search_contact():
    """Search for a contact by name"""
    search_name = search_entry.get().strip().lower()
    
    if not search_name:
        messagebox.showwarning("Empty Search", "Please enter a name to search!")
        return
    
    contact_listbox.delete(0, tk.END)
    found = False
    
    for i, contact in enumerate(Contacts_lst):
        if search_name in contact['name'].lower():
            display_text = f"{i+1}. {contact['name']} | {contact['telephone']} | {contact['relation']}"
            contact_listbox.insert(tk.END, display_text)
            found = True
    
    if not found:
        contact_listbox.insert(tk.END, "NO MATCHING CONTACTS FOUND")
        messagebox.showinfo("Not Found", f"No contacts found with name: {search_name}")

def clear_search():
    """Clear search and show all contacts"""
    search_entry.delete(0, tk.END)
    refresh_contact_list()

def clear_entries():
    """Clear all entry fields"""
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    relation_entry.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("Telephone Directory Management System")
root.geometry("900x700")
root.configure(bg="#34495E")

# Title
title_label = tk.Label(root, text="📞 TELEPHONE DIRECTORY", 
                       font=("Arial", 24, "bold"), 
                       bg="#34495E", fg="#ECF0F1")
title_label.pack(pady=20)

# Main container
main_frame = tk.Frame(root, bg="#34495E")
main_frame.pack(fill="both", expand=True, padx=20, pady=10)

# Left panel - Add Contact
left_frame = tk.Frame(main_frame, bg="#2C3E50", relief="ridge", bd=3)
left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))

tk.Label(left_frame, text="Add New Contact", font=("Arial", 16, "bold"),
         bg="#2C3E50", fg="#ECF0F1").pack(pady=15)

input_frame = tk.Frame(left_frame, bg="#2C3E50")
input_frame.pack(pady=10, padx=20)

tk.Label(input_frame, text="Name:", bg="#2C3E50", fg="white", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=8)
name_entry = tk.Entry(input_frame, width=25, font=("Arial", 10))
name_entry.grid(row=0, column=1, pady=8)

tk.Label(input_frame, text="Telephone:", bg="#2C3E50", fg="white", font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=8)
phone_entry = tk.Entry(input_frame, width=25, font=("Arial", 10))
phone_entry.grid(row=1, column=1, pady=8)

tk.Label(input_frame, text="Address:", bg="#2C3E50", fg="white", font=("Arial", 11)).grid(row=2, column=0, sticky="w", pady=8)
address_entry = tk.Entry(input_frame, width=25, font=("Arial", 10))
address_entry.grid(row=2, column=1, pady=8)

tk.Label(input_frame, text="Relation:", bg="#2C3E50", fg="white", font=("Arial", 11)).grid(row=3, column=0, sticky="w", pady=8)
relation_entry = tk.Entry(input_frame, width=25, font=("Arial", 10))
relation_entry.grid(row=3, column=1, pady=8)

button_frame = tk.Frame(left_frame, bg="#2C3E50")
button_frame.pack(pady=15)

add_btn = tk.Button(button_frame, text="➕ Add Contact", command=add_contact,
                    bg="#27AE60", fg="white", font=("Arial", 11, "bold"),
                    width=15, cursor="hand2")
add_btn.pack(pady=5)

clear_btn = tk.Button(button_frame, text="🗑️ Clear Fields", command=clear_entries,
                      bg="#E74C3C", fg="white", font=("Arial", 11, "bold"),
                      width=15, cursor="hand2")
clear_btn.pack(pady=5)

# Right panel - Contact List
right_frame = tk.Frame(main_frame, bg="#2C3E50", relief="ridge", bd=3)
right_frame.pack(side="right", fill="both", expand=True)

tk.Label(right_frame, text="Contact List", font=("Arial", 16, "bold"),
         bg="#2C3E50", fg="#ECF0F1").pack(pady=15)

# Search frame
search_frame = tk.Frame(right_frame, bg="#2C3E50")
search_frame.pack(pady=10)

tk.Label(search_frame, text="Search:", bg="#2C3E50", fg="white", font=("Arial", 11)).pack(side="left", padx=5)
search_entry = tk.Entry(search_frame, width=20, font=("Arial", 10))
search_entry.pack(side="left", padx=5)

search_btn = tk.Button(search_frame, text="🔍", command=search_contact,
                       bg="#3498DB", fg="white", font=("Arial", 10, "bold"),
                       cursor="hand2")
search_btn.pack(side="left", padx=2)

clear_search_btn = tk.Button(search_frame, text="✖", command=clear_search,
                             bg="#95A5A6", fg="white", font=("Arial", 10, "bold"),
                             cursor="hand2")
clear_search_btn.pack(side="left", padx=2)

# Contact listbox with scrollbar
list_frame = tk.Frame(right_frame, bg="#2C3E50")
list_frame.pack(pady=10, padx=15, fill="both", expand=True)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side="right", fill="y")

contact_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set,
                             font=("Courier", 10), bg="#ECF0F1",
                             height=15)
contact_listbox.pack(side="left", fill="both", expand=True)
scrollbar.config(command=contact_listbox.yview)

# Action buttons
action_frame = tk.Frame(right_frame, bg="#2C3E50")
action_frame.pack(pady=10)

view_btn = tk.Button(action_frame, text="👁️ View Details", command=view_contact_details,
                     bg="#3498DB", fg="white", font=("Arial", 10, "bold"),
                     width=12, cursor="hand2")
view_btn.grid(row=0, column=0, padx=5, pady=3)

update_btn = tk.Button(action_frame, text="✏️ Update", command=update_contact,
                       bg="#F39C12", fg="white", font=("Arial", 10, "bold"),
                       width=12, cursor="hand2")
update_btn.grid(row=0, column=1, padx=5, pady=3)

delete_btn = tk.Button(action_frame, text="🗑️ Delete", command=delete_contact,
                       bg="#E74C3C", fg="white", font=("Arial", 10, "bold"),
                       width=12, cursor="hand2")
delete_btn.grid(row=1, column=0, padx=5, pady=3)

refresh_btn = tk.Button(action_frame, text="🔄 Refresh", command=refresh_contact_list,
                        bg="#16A085", fg="white", font=("Arial", 10, "bold"),
                        width=12, cursor="hand2")
refresh_btn.grid(row=1, column=1, padx=5, pady=3)

# Contact count label
count_label = tk.Label(root, text=f"Total Contacts: 0/{MAX_CONTACTS}",
                      font=("Arial", 12, "bold"), bg="#34495E", fg="#ECF0F1")
count_label.pack(pady=10)

# Initialize display
refresh_contact_list()

# Run the application
root.mainloop()

