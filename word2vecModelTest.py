from gensim.models import Word2Vec
from gensim.utils import simple_preprocess
from gensim.models.word2vec import LineSentence
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import os
import sqlite3
import shutil
from tqdm import tqdm
# Function to preprocess the corpus and train the Word2Vec model

def train_word2vec(corpus):
    # Initialize Word2Vec model
    model = Word2Vec(sentences=corpus, vector_size=100, window=5, min_count=1, workers=4)
    
    # Train Word2Vec model
    model.train(corpus, total_examples=len(corpus), epochs=10)  # Increase epochs for better training
    
    return model

# Function to calculate similarity between two terms
def calculate_similarity(model, word1, word2):
    # Check if both words are present in the model's vocabulary
    if word1 not in model.wv.key_to_index or word2 not in model.wv.key_to_index:
        print("One or both words are not present in the vocabulary.")
        return None

    # Get word embeddings for the two words
    embedding1 = model.wv.get_vector(word1)
    embedding2 = model.wv.get_vector(word2)

    # Calculate cosine similarity between the embeddings
    similarity_score = cosine_similarity([embedding1], [embedding2])[0][0]

    return similarity_score

def print_vocabulary(model):
    count = 0
    for word in model.wv.key_to_index:
        count+= 1
        print(word)
    print(count)

def combine_word2vec_models(model_paths):
    combined_model = None
    
    for model_path in model_paths:
        model = Word2Vec.load(model_path)
        
        if combined_model is None:
            combined_model = model
        else:
            combined_model.build_vocab(model.wv, update=True)
            combined_model.train(model.wv, total_examples=combined_model.corpus_count, epochs=combined_model.epochs)
    
    return combined_model

def combine_word2vec_models_from_directory(directory_path):
    combined_model = None
    
    # Get paths of all files in the directory
    for filename in os.listdir(directory_path):
        if filename.endswith('.bin'):  # Assuming model files have .bin extension
            model_path = os.path.join(directory_path, filename)
            print(model_path)
            model = Word2Vec.load(model_path)
            
            if combined_model is None:
                combined_model = model
            else:
                combined_model.build_vocab([list(model.wv.index_to_key)], update=True)
                combined_model.train([list(model.wv.index_to_key)], total_examples=combined_model.corpus_count, epochs=combined_model.epochs)
    
    return combined_model

#directory_name = 'originalcopy'
#train_word2vec_from_files(directory_name)


# Example corpus
#directory_path = '../snomedCTProject'
#combined_model = combine_word2vec_models_from_directory(directory_path)
#combined_model_path = 'final.bin'
#combined_model.save(combined_model_path)
# Define the file path

## Define the file path
#file_path = 'checks copy/final.txt'
#
## Get the total number of sentences for progress bar
#total_sentences = 29277936  # You can also use sum(1 for _ in LineSentence(file_path))
#model = Word2Vec(min_count=1)
#
## Set batch size for vocabulary updates
#batch_size = 5000000
#
## Initialize tqdm progress bar for vocabulary building
#progress_bar = tqdm(total=total_sentences, desc="Building vocabulary", unit="sentence")
#
## Counter for sentences processed
#processed_sentences = 0
#
## Initialize a list to hold sentences for batch updates
#batch_sentences = []
#
## Loop through sentences to build vocabulary
#for sentence in LineSentence(file_path):
#    batch_sentences.append(sentence)  # Add sentence to the batch
#    processed_sentences += 1  # Increment counter
#    
#    if len(batch_sentences) == batch_size:  # Check if batch is full
#        if processed_sentences <= batch_size:  # First batch, initialize vocabulary
#            model.build_vocab(batch_sentences)
#        else:  # Subsequent batches, update vocabulary
#            model.build_vocab(batch_sentences, update=True)
#            
#        # Update progress bar
#        progress_bar.update(batch_size)
#        
#        # Clear batch
#        batch_sentences = []
#
## Process remaining sentences in the last batch
#if batch_sentences:
#    if processed_sentences <= batch_size:  # First batch, initialize vocabulary
#        model.build_vocab(batch_sentences)
#    else:  # Subsequent batches, update vocabulary
#        model.build_vocab(batch_sentences, update=True)
#        
#    # Update progress bar
#    progress_bar.update(len(batch_sentences))
#
## Close the progress bar
#progress_bar.close()

# Train Word2Vec model
#model.train(LineSentence(file_path), total_examples=model.corpus_count, epochs=5, compute_loss=True)

# Save the trained model
#model_file_name = 'word2vec_model.bin'
#model.save(model_file_name)
#print(f"Model saved to: {model_file_name}")
#
#model = Word2Vec.load('test/pubmed24n1082_article_titles.bin')
#answer = calculate_similarity(model, "home", "heart")
#print(answer)
#print(print_vocabulary(model))

model = Word2Vec.load("word2vec_model.bin")
#
def average_vector(phrase, model):
    vectors = []
    for word in simple_preprocess(phrase):
        if word in model.wv.key_to_index:
            vectors.append(model.wv[word])
    if vectors:
        return np.mean(vectors, axis=0)
    else:
        return np.zeros(model.vector_size)

phrase1 = input("Enter a single word: ")
phrase2 = input("Enter a single word again: ")

# Calculate the average vectors for the phrases
avg_vector1 = average_vector(phrase1, model)
avg_vector2 = average_vector(phrase2, model)

# Calculate the cosine similarity between the average vectors
similarity = cosine_similarity([avg_vector1], [avg_vector2])[0][0]

print("Similarity between '{}' and '{}': {}".format(phrase1, phrase2, similarity))

#
#print(len(word_vectors))
#
#model = Word2Vec.load("originalcopy/pubmed24n0002_article_titles.bin")
#word_vectors = model.wv
#print(len(word_vectors))


#model = Word2Vec.load("merged_model.bin")
#word_vectors = model.wv
#print(word_vectors)
#file_path = 'checks copy/final.txt'
#with open(file_path, 'r') as file:
#    # Count the number of lines
#    num_lines = sum(1 for line in file)
#
#print("Number of lines in the file:", num_lines)++