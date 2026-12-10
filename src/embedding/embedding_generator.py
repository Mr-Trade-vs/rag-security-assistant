from embedding.loader_model import model

def embedding_generator(text):
    return model.encode(text)