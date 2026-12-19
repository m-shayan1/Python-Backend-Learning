# Writing text to a new file using 'with open'

with open("sample.txt", "w") as file:
    file.write("Hello! This is my first file created with Python.\n")
    file.write("I am practicing File Handling today.\n")

print("File written successfully!")