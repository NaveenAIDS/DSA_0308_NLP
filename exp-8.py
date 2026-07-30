# Stochastic POS tagging

word_probability = {
    "dog": {"NN": 0.9, "VB": 0.1},
    "run": {"VB": 0.8, "NN": 0.2},
    "fast": {"RB": 0.7, "JJ": 0.3}
}

words = ["dog", "run", "fast"]

print("Word\tPOS Tag")
print("----------------")

for word in words:

    tag = max(word_probability[word],
              key=word_probability[word].get)

    print(word, "\t", tag)
