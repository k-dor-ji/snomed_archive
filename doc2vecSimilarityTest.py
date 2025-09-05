from gensim.models.doc2vec import Doc2Vec
from gensim.utils import simple_preprocess

# Load the pre-trained Doc2Vec model
model_path = "model/trained_model.doc2vec"  # Replace with the path to your pre-trained model
doc2vec_model = Doc2Vec.load(model_path)

# Example phrases
phrases = ["myocardial infarction", "heart attack"]

# Infer vectors for the phrases
inferred_vectors = [doc2vec_model.infer_vector(simple_preprocess(phrase)) for phrase in phrases]

# Test phrase similarity
for i, phrase in enumerate(phrases):
    print(f"Most similar phrases to '{phrase}':")
    similar_phrases = doc2vec_model.docvecs.most_similar([inferred_vectors[i]], topn=5)
    for similar_phrase, similarity in similar_phrases:
        print(f"{similar_phrase} - Similarity: {similarity:.4f}")
    print()
