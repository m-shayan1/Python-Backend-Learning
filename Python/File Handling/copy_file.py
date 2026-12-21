# Copy the content of one file into another file

with open("original.txt", "w") as f:
    f.write("This is the original file.\n")
    f.write("I am practicing how to copy files in Python.\n")

with open("original.txt", "r") as source:
    content = source.read()

with open("copy.txt", "w") as target:
    target.write(content)

print("File copied! Content of copy.txt:")
with open("copy.txt", "r") as f:
    print(f.read())