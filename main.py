contacts = []

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter contact phone number: ")
    if len(phone) != 10 :
        print("Invalid phone number. Please enter a 10-digit number.")
        return
    email = input("Enter contact email: ")
    contacts.append({"Name": name, "Phone": phone, "Email": email})
    print("Contact added successfully!")

def view_contacts():
    if len(contacts) == 0:
        print("No contacts found.")
    else:
        for contact in contacts:
            print(contact)

def search_contact():
    search_name = input("Enter contact name: ").lower()
    for contact in contacts:
        if contact["Name"].lower() == search_name:
            print("Contact found:")
            print(contact)
            return
    print("Contact not found.")

def delete_contact():
    delete_name = input("Enter contact name: ").lower()
    for contact in contacts:
        if contact["Name"].lower() == delete_name:
            contacts.remove(contact)
            print("Contact deleted successfully!")
            return
    print("Contact not found.")

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")