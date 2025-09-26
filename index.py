def reverse_words(text):
    words = text.split()
    reversed_words = [word[::-1] for word in words]
    return ' '.join(reversed_words)

sentence = input("Enter a sentence: ")
print("Reversed:", reverse_words(sentence))