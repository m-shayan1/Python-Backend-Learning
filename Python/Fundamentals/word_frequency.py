# Count how many times each word appears in a sentence using a dictionary

sentence = input("Enter a sentence: ").lower()
words = sentence.split()

frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("\nWord count:")
for word, count in frequency.items():
    print(f"{word}: {count}")
