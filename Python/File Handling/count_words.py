# Counting lines and words in a text file

# Creating a small sample text file first
with open("story.txt", "w") as f:
    f.write("Python is fun to learn.\n")
    f.write("I practice a little bit every day.\n")

with open("story.txt", "r") as f:
    lines = f.readlines()

line_count = len(lines)
word_count = sum(len(line.split()) for line in lines)

print("Total lines:", line_count)
print("Total words:", word_count)