def remove_punctuation(line):
    line = line.replace("—"," ").replace("-"," ").replace("."," ")
    line = line.replace(","," ").replace(";"," ").replace("?"," ")
    line = line.strip("\'").replace(":", " ")
    line = line.replace('“'," ").replace('”'," ").replace("‘"," ")
    line = line.replace(")"," ").replace("("," ").replace("\""," ").replace("!"," ")
    return line

vocab = list()

fhand = open('pride.txt', "r", encoding='utf-8')

for line in fhand:
    line = remove_punctuation(line)

    pieces = line.split()

    word_list = [p.lower() for p in pieces]

    for word in word_list:
        vocab.append(word)

word_set = set(vocab)

count = 0
for word in word_set:
    print(word)
    count += 1
    if count > 40:
        break

print("Total words in the book =", len(vocab))
print("Number of distinct words =", len(word_set))

assert len(word_set) < len(vocab)
