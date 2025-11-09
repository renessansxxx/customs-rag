from sentence_transformers import SentenceTransformer

model = SentenceTransformer('intfloat/e5-base-v2')

    return model.encode(text).tolist()
