from collections import Counter

text = input("Enter a sentence: ")

words = text.lower().split()
frequency = Counter(words)

print("\nWord Frequency:")
for word, count in frequency.items():
    print(f"{word}: {count}")
