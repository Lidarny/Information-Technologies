import string

with open("article.txt", "r", encoding="utf-8") as f:
    text = f.read()
text = text.lower()
for char in string.punctuation:
    text = text.replace(char, " ")
words = text.split()
word_counts = {}
for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

sorted_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)

for word, count in sorted_words[:5]:
    print(f"{word}: {count}")