# Simple shopping list program using a list and a menu

shopping = []

while True:
    print("\n1. Add item  2. Remove item  3. Show list  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        item = input("Item name: ")
        shopping.append(item)
        print(item, "added.")
    elif choice == "2":
        item = input("Item to remove: ")
        if item in shopping:
            shopping.remove(item)
            print(item, "removed.")
        else:
            print("Item not in list.")
    elif choice == "3":
        print("Shopping List:", shopping if shopping else "Empty")
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Invalid choice.")
