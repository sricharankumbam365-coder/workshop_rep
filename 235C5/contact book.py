contacts = {}
while True:
    choice = input("Add/Search/Delete/Exit: ").lower()
    if choice == 'add':
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone
    elif choice == 'search':
        name = input("Name: ")
        print(contacts.get(name, "Not found"))
    elif choice == 'delete':
        name = input("Name: ")
        contacts.pop(name, None)
    elif choice == 'exit':
        break
