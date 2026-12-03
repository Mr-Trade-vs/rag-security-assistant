from sentence_transformers import SentenceTransformer
from sentence_transformers import util

# We load a small pre-trained model

model = SentenceTransformer('all-MiniLM-L6-v2')

phrases = [
    "hay que sanitizar las entradas del usuario para evitar inyección SQL",
    "la inyección de código SQL es una vulnerabilidad crítica en aplicaciones web",
    "la firma digital permite verificar la autenticidad de un documento",
    "si alguien modifica el payload de un json, la firma encontrara la modificación e invalidara el token de acceso",
    "los services son usados en el patron MVC"
    ]

# Transform our phrases into tokens to be embedding
embeddings = model.encode(phrases)

results = util.cos_sim(embeddings, embeddings)
print(results)