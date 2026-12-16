sentence = "Python programming improves logical thinking"

words = sentence.split()

longest = ""

for word in words:

    if len(word) > len(longest):
        longest = word

print("Longest Word:", longest)