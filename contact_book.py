import json
import os

CONTACTS_FILE = "contacts.json"

def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        try:
            with open(CONTACTS_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Warning: contacts.json corrupted. Starting with empty contact list.")
            return []
    return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

def display_contacts(contacts):
    if not contacts:
        print("No contacts found.")
    else:
        print("\nContacts List:")
        for idx, contact in enumerate(contacts, 1):
            print(f"{idx}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")

def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()
    if name and phone and email:
        contacts.append({"name": name, "phone": phone, "email": email})
        print("Contact added successfully.")
    else:
        print("All fields are required.")

def search_contacts(contacts):
    query = input("Enter name to search: ").strip().lower()
    results = [c for c in contacts if query in c['name'].lower()]
    if results:
        print(f"\nSearch results for '{query}':")
        for idx, contact in enumerate(results, 1):
            print(f"{idx}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
    else:
        print("No matching contacts found.")

def delete_contact(contacts):
    display_contacts(contacts)
    if contacts:
        try:
            idx = int(input("Enter contact number to delete: "))
            if 1 <= idx <= len(contacts):
                confirm = input(f"Are you sure you want to delete {contacts[idx - 1]['name']}? (y/n): ").lower()
                if confirm == 'y':
                    removed = contacts.pop(idx - 1)
                    print(f"Deleted contact: {removed['name']}")
                else:
                    print("Deletion cancelled.")
            else:
                print("Invalid contact number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    contacts = load_contacts()

    while True:
        print("\n--- Contact Book Menu ---")
        print("1. View Contacts")
        print("2. Add Contact")
        print("3. Search Contacts")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            display_contacts(contacts)
        elif choice == '2':
            add_contact(contacts)
            save_contacts(contacts)
        elif choice == '3':
            search_contacts(contacts)
        elif choice == '4':
            delete_contact(contacts)
            save_contacts(contacts)
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
