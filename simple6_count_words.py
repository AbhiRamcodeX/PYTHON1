# Count how many times each word appears
sentence = "python is easy and python is fun"
words = sentence.split()
count = {}

for w in words:
    if w in count:
        count[w] += 1
    else:
        count[w] = 1

print(count)
