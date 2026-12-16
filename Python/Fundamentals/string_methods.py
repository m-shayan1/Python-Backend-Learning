# Practicing common string methods

text = "  python backend learning  "

print("Original:", repr(text))
print("Strip spaces:", text.strip())
print("Uppercase:", text.strip().upper())
print("Title case:", text.strip().title())
print("Replace:", text.strip().replace("learning", "practice"))
print("Split words:", text.strip().split())

# Simple palindrome check
word = input("\nEnter a word to check palindrome: ").lower()
if word == word[::-1]:
    print("Yes! It is a palindrome.")
else:
    print("No, it is not a palindrome.")
