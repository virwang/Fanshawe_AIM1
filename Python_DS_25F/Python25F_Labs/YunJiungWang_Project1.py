'''
File: YunJiungWang_Project1.py
Author: Yun Jiung Wang
Date: October 22, 2025
Description: This script creates a contact management system that allows users to add, update, search, delete, and display contacts with input validation.
'''

import re

# Global variable
contact_info_dic = {"contacts": []}

# ------------------------
# Input validation
# ------------------------
def input_validation(field, value):
    errors = []
    if field == "name":
        if not value.strip():
            errors.append("Name is mandatory.")
        elif not re.match(r"^[A-Za-z\s]+$", value.strip()):
            errors.append("Invalid name, letters only.")
        elif any(c["name"].lower() == value.strip().lower() for c in contact_info_dic["contacts"]):
            errors.append("Name already exists.")

    elif field == "phone":
        pattern = re.compile(r"^(?:\+1\s?)?(?:\(?[2-9]\d{2}\)?[\s-]?)?[2-9]\d{2}[\s-]?\d{4}$")
        if not value.strip():
            errors.append("Phone number is mandatory.")
        elif not pattern.match(value.strip()):
            errors.append("Invalid Canadian phone number.")

    elif field == "email":
        pattern = r"[^@]+@[^@]+\.[^@]+"
        if not value.strip():
            errors.append("Email is mandatory.")
        elif not re.match(pattern, value.strip()):
            errors.append("Invalid email format.")
    return errors


# ------------------------
# CRUD Functions
# ------------------------
def create_contact():
    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip()
    phone = input("Enter phone (North America phone number only): ").strip()

    name_err = input_validation("name", name)
    email_err = input_validation("email", email)
    phone_err = input_validation("phone", phone)

    if name_err or email_err or phone_err:
        print("\n".join(name_err + email_err + phone_err))
        return False

    contact_info_dic["contacts"].append({"name": name, "email": email, "phone": phone})
    print(f"\n✅ Contact created: {name} | {email} | {phone}\n")
    return True


def read_contact(name=None, silent=False):
    if name is None:
        name = input("Enter name to search: ").strip()
    for c in contact_info_dic["contacts"]:
        if c["name"].lower() == name.lower():
            if not silent:
                print(f"\nName: {c['name']} | Email: {c['email']} | Phone: {c['phone']}\n")
            return c
    if not silent:
        print(f"\n No contact found for '{name}'.\n")
    return None


def update_contact(field):
    name = input("Enter the name to update: ").strip()
    contact = read_contact(name, silent=True)
    if not contact:
        print(f"\n No contact found for '{name}'.\n")
        return False

    if field == "phone":
        new_phone = input(f"Enter new phone: ").strip()
        if not new_phone:
            print("\nNo changes made.\n")
            return False
        errors = input_validation("phone", new_phone)
        if errors:
            print("\n".join(errors))
            return False
        contact["phone"] = new_phone
        print(f"\n Updated phone for '{contact['name']}' → {new_phone}\n")
        print(f'\n New Contact Info: Name: {contact["name"]} | Email: {contact["email"]} | Phone: {contact["phone"]}\n')
        return True

    elif field == "email":
        new_email = input(f"Enter new email: ").strip()
        if not new_email:
            print("\nNo changes made.\n")
            return False
        errors = input_validation("email", new_email)
        if errors:
            print("\n".join(errors))
            return False
        contact["email"] = new_email
        print(f"\n Updated email for '{contact['name']}' → {new_email}\n")
        print(f'\n New Contact Info: Name: {contact["name"]} | Email: {contact["email"]} | Phone: {contact["phone"]}\n')
        return True


def delete_contact():
    name = input("Enter name to delete: ").strip()

    if not name:
        print("\nNo name entered. No changes made.\n")
        return False
     
    for c in contact_info_dic["contacts"]:
        if c["name"].lower() == name.lower():
            contact_info_dic["contacts"].remove(c)
            print(f"\n Contact '{name}' deleted.\n")
            return True
    print(f"\n No contact found for '{name}'.\n")
    return False

def list_all_contacts(sorted_by_name=True):
    contacts = contact_info_dic["contacts"]

    if not contacts:
        print("\n(No contacts found.)\n")
        return False

    if sorted_by_name:
        contacts = sorted(contacts, key=lambda c: c["name"].lower())

    print("\n=== Contact List ===")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} | {c['email']} | {c['phone']}")
    print("====================\n")
    return True


# ------------------------
# Menu
# ------------------------
def menu():
    while True:
        print("""
===== Menu: =====
1. Add a contact 
2. Update a contact’s phone number 
3. Update a contact’s email address 
4. Search for a contact by name
5. Delete a contact 
6. Display all contacts, sorted by name 
7. Exit
""")
        choice = input("Enter option [1-7]: ").strip()

        if choice == "1":
            if not create_contact():
                break  # Error -> exit program
            continue  # Success -> show menu again

        elif choice == "2":
            if not update_contact("phone"):
                break
            continue

        elif choice == "3":
            if not update_contact("email"):
                break
            continue

        elif choice == "4":
            if not read_contact():
                break
            continue

        elif choice == "5":
            if not delete_contact():
                break
            continue

        elif choice == "6":
            if not list_all_contacts():
                break
            continue

        elif choice == "7":
            print("\n Exiting program. Goodbye!\n")
            break

        else:
            print("\n Invalid option. Try again.\n")


# ------------------------
if __name__ == "__main__":
    menu()