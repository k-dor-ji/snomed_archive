from gensim.models import doc2vec
from scipy import spatial
model = 'trained_model_part2.doc2vec'
d2v_model = doc2vec.Doc2Vec.load(model)

fisrt_text = 'Rheumatoid Factor Quantitative'
second_text = 'Rheumatoid Factor Qualitative'

vec1 = d2v_model.infer_vector(fisrt_text.split())
vec2 = d2v_model.infer_vector(second_text.split())

cos_distance = spatial.distance.cosine(vec1, vec2)
print(cos_distance)
# cos_distance indicates how much the two texts differ from each other:
# higher values mean more distant (i.e. different) texts