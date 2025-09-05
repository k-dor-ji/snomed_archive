from gensim.models.doc2vec import Doc2Vec
from gensim.utils import simple_preprocess

def calculate_similarity(model_file, phrase1, phrase2):
    # Load the Doc2Vec model
    model = Doc2Vec.load(model_file)

    # Preprocess the phrases
    tokens1 = simple_preprocess(phrase1)
    tokens2 = simple_preprocess(phrase2)

    # Infer vectors for the phrases
    vector1 = model.infer_vector(tokens1)
    vector2 = model.infer_vector(tokens2)

    # Check if the phrases are identical
    if phrase1 == phrase2:
        # If identical, set similarity score to 1
        similarity_percentage = 100
    else:
        # Calculate the cosine similarity between the vectors
        similarity = model.dv.cosine_similarities(vector1, [vector2])[0]
        
        # Scale similarity from -1 to 1 to 0 to 100
        similarity_percentage = (similarity + 1) * 50

    return similarity_percentage
def lexical_similarity_percentage(phrase1, phrase2):
    """
    Calculates the lexical similarity percentage between two phrases.
    Lexical similarity is based on the length of the common prefix of the two phrases.

    Args:
    phrase1 (str): The first phrase.
    phrase2 (str): The second phrase.

    Returns:
    float: The lexical similarity percentage.
    """
    # Calculate the length of the common prefix
    common_prefix_length = 0
    for char1, char2 in zip(phrase1, phrase2):
        if char1 == char2:
            common_prefix_length += 1
        else:
            break

    # Calculate the lexical similarity percentage
    max_length = max(len(phrase1), len(phrase2))
    similarity_percentage = (common_prefix_length / max_length) * 100

    return similarity_percentage

# Example usage
phrase1 = "Rheumatoid factor qualitative"
phrase2 = "Rheumatoid factor quantitative"

similarity_percentage = lexical_similarity_percentage(phrase1, phrase2)
print(f"Lexical similarity percentage between '{phrase1}' and '{phrase2}': {similarity_percentage:.2f}%")

# Example usage
model_file = 'model/doc2vec_model_epoch60.model'

similarity_percentage = calculate_similarity(model_file, phrase1, phrase2)
print(f"Similarity between '{phrase1}' and '{phrase2}': {similarity_percentage:.2f}%")

