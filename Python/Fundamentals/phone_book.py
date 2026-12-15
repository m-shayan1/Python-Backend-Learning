# Simple phone book using a dictionary

phone_book = {
    "Ali": "0300-1234567",
    "Sara": "0321-7654321",
}

while True:
    print("\n1. Add contact  2. Search  3. Show all  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        number = input("Phone number: ")
        phone_book[name] = number
        print("Contact saved!")
    elif choice == "2":
        name = input("Search name: ")
        print(phone_book.get(name, "Contact not found."))
    elif choice == "3":
        for name, number in phone_book.items():
            print(f"{name}: {number}")
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
