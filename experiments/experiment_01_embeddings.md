# Experiment Section

## Experiment #1 - Embeddings Validation and Semantic Similarity

### Objective

I made this experiment to check if an embedding models groups semantically similar phrases of cybersecurity close between then instead of phrases with a different core meaning.

### Method

I used a pre-trained model named ```all-MiniLM-L6-v2``` of ```sentence-transformers```. I tested with the next one 5 spanish phrases:

**"hay que sanitizar las entradas del usuario para evitar inyección SQL"**,
**"la inyección de código SQL es una vulnerabilidad crítica en aplicaciones web"**,
**"la firma digital permite verificar la autenticidad de un documento"**,
**"si alguien modifica el payload de un json, la firma encontrara la modificación e invalidara el token de acceso"**,
**"los services son usados en el patron MVC"**

### Results

```
tensor([[1.0000, 0.5349, 0.2359, 0.2825, 0.3135],
        [0.5349, 1.0000, 0.1721, 0.1879, 0.2127],
        [0.2359, 0.1721, 1.0000, 0.3551, 0.2914],
        [0.2825, 0.1879, 0.3551, 1.0000, 0.3839],
        [0.3135, 0.2127, 0.2914, 0.3839, 1.0000]])
```

### Finding and Conclusions

I discover phrases with the same topic are closet between then. But model also groups phrase by shared domain vocabulary more than the specific concept of security, that is a real limitation that happen when we use generic embedding models on a special technical domain. And I must consider this issue for the next project stages. However, is a initial discovering that I'm sure need too many more adjustements and evaluations.