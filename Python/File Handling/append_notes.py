# Appending daily notes to a text file without erasing old text

note = input("Write a quick note to save: ")

with open("my_notes.txt", "a") as file:
    file.write(note + "\n")

print("Note saved to my_notes.txt!")