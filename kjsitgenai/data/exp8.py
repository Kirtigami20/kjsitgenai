
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Heatwave data
data = [
    "Heatwaves cause high temperatures",
    "Drink water to prevent dehydration",
    "Heatwaves cause heatstroke",
    "Weather monitoring predicts heatwaves"
]

# Generate embeddings
model = TfidfVectorizer()
vectors = model.fit_transform(data)

# User query
query = input("Enter query: ")

# Calculate similarity
q = model.transform([query])
score = cosine_similarity(q, vectors)

# Display best matching text
index = score.argmax()

print("Retrieved Text:", data[index])
