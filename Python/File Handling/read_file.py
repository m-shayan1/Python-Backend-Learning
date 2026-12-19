# Reading a text file line by line

# Make sure sample.txt exists (run write_file.py first, or this creates it)
with open("sample.txt", "w") as f:
    f.write("Line 1: Learning Python\n")
    f.write("Line 2: Practicing File Reading\n")
    f.write("Line 3: Next step is Backend!\n")

with open("sample.txt", "r") as file:
    print("File contents:")
    for line in file:
        print(line.strip())