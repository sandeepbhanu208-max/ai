
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# Training data
texts = [
    "I love this product",
    "This is amazing",
    "Very good experience",
    "I am happy",
    "Excellent service",
    "I hate this product",
    "Very bad experience",
    "This is terrible",
    "I am disappointed",
    "Worst service"
]

labels = [
    "Positive", "Positive", "Positive",
    "Positive", "Positive",
    "Negative", "Negative", "Negative",
    "Negative", "Negative"
]

# Create text classification model
model = make_pipeline(
    CountVectorizer(),
    MultinomialNB()
)

# Train the model
model.fit(texts, labels)

# Take user input
message = input("Enter a sentence: ")

# Predict sentiment
prediction = model.predict([message])

print("Text:", message)
print("Sentiment:", prediction[0])

# Display prediction probability
probability = model.predict_proba([message])
print("Confidence:", round(max(probability[0]) * 100, 2), "%")
