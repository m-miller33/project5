import csv
import matplotlib.pyplot as plt
from scipy import stats

titles = []
vocab_size = []
reading_score = []
genre = []

with open('pride.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        titles.append(row['title'])
        vocab_size.append(float(row['vocab_size']))
        reading_score.append(float(row['reading_score']))
        genre.append(row['genre'])

plt.scatter(vocab_size, reading_score)
plt.xlabel("Vocab Size (words)")
plt.ylabel("Reading Score")
plt.title("Reading Score vs Vocab Size")
plt.show()

slope, intercept, r_value, p_value, std_err = stats.linregress(vocab_size, reading_score)

print("Slope:", slope)
print("Intercept:", intercept)
print("Equation: reading_score =", slope, "* vocab_size +", intercept)

genr = list(set(genre))

for g in genr:
    xs = []
    ys = []
    for i in range(len(genre)):
        if genre[i] == g:
            xs.append(vocab_size[i])
            ys.append(reading_score[i])

    plt.scatter(xs, ys, label=g)

plt.xlabel("Vocab Size (words)")
plt.ylabel("Reading Score")
plt.title("Reading Score vs Vocab Size by Genre")
plt.legend()
plt.show()

genre_counts = {}

for g in genre:
    if g not in genre_counts:
        genre_counts[g] = 1
    else:
        genre_counts[g] += 1

plt.bar(genre_counts.keys(), genre_counts.values())
plt.xlabel("Genre")
plt.ylabel("Count")
plt.title("Number of Books per Genre")
plt.show()
