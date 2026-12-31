import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


# Save contacts to JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add a new contact
def add_contact(contacts):
    name = input("Enter contact name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    if name.lower() in (key.lower() for key in contacts):
        print("Contact already exists!")
        return

    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email
    }

    save_contacts(contacts)
    print("Contact added successfully!")


# View all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts available!")
        return

    print("\n========== SAVED CONTACTS ==========")

    for name, details in contacts.items():
        print("\nName:", name)
        print("Phone:", details["phone"])
        print("Email:", details["email"])


# Search for a contact
def search_contact(contacts):
    name = input("Enter name to search: ").strip()

    for contact_name, details in contacts.items():
        if contact_name.lower() == name.lower():
            print("\nContact Found!")
            print("Name:", contact_name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])
            return

    print("Contact not found!")


# Update contact
def update_contact(contacts):
    name = input("Enter contact name to update: ").strip()

    for contact_name in contacts:
        if contact_name.lower() == name.lower():
            phone = input("Enter new phone number: ").strip()
            email = input("Enter new email address: ").strip()

            contacts[contact_name]["phone"] = phone
            contacts[contact_name]["email"] = email

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found!")


# Delete contact
def delete_contact(contacts):
    name = input("Enter contact name to delete: ").strip()

    for contact_name in contacts:
        if contact_name.lower() == name.lower():
            del contacts[contact_name]
            save_contacts(contacts)
            print("Contact deleted successfully!")
            return

    print("Contact not found!")


# Main application
def main():
    contacts = load_contacts()

    while True:
        print("\n================================")
        print("        CONTACT BOOK")
        print("================================")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Thank you for using Contact Book!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()