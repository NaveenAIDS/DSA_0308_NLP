import nltk
from nltk.stem import WordNetLemmatizer

# Create Lemmatizer object
lemmatizer = WordNetLemmatizer()

# List of words
words = [
    "cars",
    "running",
    "studies",
    "better",
    "wolves"
]

print("Original Word\tLemma")
print("-----------------------")

# Morphological analysis
for word in words:

    lemma = lemmatizer.lemmatize(word)

    print(word, "\t\t", lemma)
