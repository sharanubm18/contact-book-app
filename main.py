import json
import os

FILE_NAME = "contacts.json"

# Load contacts from file
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

# Save contacts to file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts(contacts)
    print("✅ Contact added successfully!")

# View contacts
def view_contacts(contacts):
    if not contacts:
        print("📭 No contacts found.")
        return

    print("\n📒 Contact List:")
    for i, contact in enumerate(contacts):
        print(f"\n{i+1}. {contact['name']}")
        print(f"   📞 {contact['phone']}")
        print(f"   📧 {contact['email']}")

# Search contact
def search_contact(contacts):
    search = input("Enter name to search: ").lower()
    found = False

    for contact in contacts:
        if search in contact["name"].lower():
            print(f"\n🔍 Found:")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            found = True

    if not found:
        print("❌ Contact not found.")

# Delete contact
def delete_contact(contacts):
    name = input("Enter name to delete: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            save_contacts(contacts)
            print("🗑️ Contact deleted.")
            return

    print("❌ Contact not found.")

# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n📱 Contact Book")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("👋 Exiting...")
            break
        else:
            print("⚠️ Invalid choice")

if __name__ == "__main__":
    main()