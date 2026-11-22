from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the SBERT model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Two sample project descriptions
project1 = "An AI system that detects student attendance using facial recognition."

project2 = "A face recognition based system for automatically recording student attendance."

# Convert descriptions into embeddings
embedding1 = model.encode(project1)
embedding2 = model.encode(project2)

print("Project 1 embedding size:", len(embedding1))
print("Project 2 embedding size:", len(embedding2))

# Calculate cosine similarity
similarity = cosine_similarity(
    [embedding1],
    [embedding2]
)[0][0]

print("Similarity score:", similarity)
print("Similarity percentage:", round(similarity * 100, 2), "%")