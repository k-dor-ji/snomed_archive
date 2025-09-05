from gensim.models.doc2vec import Doc2Vec
from gensim.utils import simple_preprocess
from sklearn.metrics.pairwise import cosine_similarity

# Load the pre-trained Doc2Vec model
model_path = "trained_model_part2.doc2vec"  # Replace with the path to your pre-trained model
doc2vec_model = Doc2Vec.load(model_path)

# Example phrases
phrase1 = "Rheumatoid factor qualitative"
phrase2 = "Rheumatoid factor quantitative"

# Infer vectors for the phrases
vector1 = doc2vec_model.infer_vector(simple_preprocess(phrase1))
vector2 = doc2vec_model.infer_vector(simple_preprocess(phrase2))

# Calculate cosine similarity between the inferred vectors
similarity_score = cosine_similarity([vector1], [vector2])[0][0]
print(f"Similarity score between '{phrase1}' and '{phrase2}': {similarity_score:.4f}")
