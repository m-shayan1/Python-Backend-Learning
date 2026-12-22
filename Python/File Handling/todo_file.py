# Simple to-do list that saves tasks in a text file

FILE = "todo.txt"

while True:
    print("\n1. Add task  2. Show tasks  3. Clear all  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("Task: ")
        with open(FILE, "a") as f:
            f.write(task + "\n")
        print("Task saved!")
    elif choice == "2":
        try:
            with open(FILE, "r") as f:
                tasks = f.readlines()
            if not tasks:
                print("No tasks yet.")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t.strip()}")
        except FileNotFoundError:
            print("No tasks yet.")
    elif choice == "3":
        open(FILE, "w").close()
        print("All tasks cleared.")
    elif choice == "4":
        break