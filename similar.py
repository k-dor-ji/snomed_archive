import gensim
from gensim.models.doc2vec import Doc2Vec, TaggedDocument
from nltk.tokenize import word_tokenize
from gensim.models.doc2vec import Doc2Vec
import string

data = ''

with open('thisistheoutput.txt', 'r', encoding='utf-8') as file:
    for line in file:
        # Remove punctuations except hyphens and apostrophes between words
        line = line.translate(str.maketrans('', '', string.punctuation.replace('-', '').replace("'", '')))

        # Retain hyphens and apostrophes between words
        line = line.replace("- ", "-").replace(" '", "'")

        # Append processed line to the result
        data += line

tagged_data = [TaggedDocument(words=word_tokenize(_d.lower()), tags=[str(i)]) for i, _d in enumerate(data)]

model = gensim.models.doc2vec.Doc2Vec(vector_size=30, min_count=2, epochs=80)
model.build_vocab(tagged_data)
model.train(tagged_data, total_examples=model.corpus_count, epochs=80)
model.save("d2v.model")
model = Doc2Vec.load("d2v.model")
similar_doc = model.docvecs.most_similar('heart')
print(similar_doc[0])

