# Handling FileNotFoundError with try, except, and finally

filename = "file_that_does_not_exist.txt"

try:
    with open(filename, "r") as f:
        print(f.read())
except FileNotFoundError:
    print(f"Sorry, '{filename}' was not found.")
finally:
    print("File check finished.")