from sentence_transformers import SentenceTransformer

# Load the model you cloned
model = SentenceTransformer("sinhala-farming-qa-model")

# Test sentence
text = "How to control pests in rice?"

embedding = model.encode(text)

print("Embedding vector length:", len(embedding))