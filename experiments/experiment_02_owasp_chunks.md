# Experiment Section

## Experiment #2 - Testing With Direct and Indirect Questions

### Objective

I want to check if a model with a provided context (That includes id, title and description concatenated) model is available to answer direct questions like used title vocabulary, and indirect questions as describe the topic problem but didn't name it

### Method

I bring 4 categories from **OWASP TOP 10**, to be specific: 
- **Broken Access Control**
- **Security Misconfiguration**
- **Software Supply Chain Failures**
- **Cryptographic Failures**

That included an **id**, **title** and **description** for each category, then I concatenated them to start embedding process (I still using the pre-trained model ```all-MiniLM-L6-v2```)

To test this "context" I created 4 questions to compare their embeddings with context embedding for each category. Each question is about:
1. **Direct Question**
2. **Indirect Question**
3. **One text that only used the 4 titles of each category**
4. **Question no related with thematic**

You can check context and question details on [```owasp_chunk_embedding.py```](owasp_chunk_embedding.py)

### Results

```
tensor([[0.1974, 0.3700, 0.6409, 0.0901],
        [0.5480, 0.2804, 0.0576, 0.0254],
        [0.4057, 0.5150, 0.4613, 0.3244],
        [0.0700, 0.0204, 0.1056, 0.0028]])
```

### Finding and Conclusions

Direct and Indirect questions get the wanted results, got higher results for the specified category, however the other 2 questions give is a valuable results:

3rd question (Mixed the 4 titles on one sentence) dilute the results between the 4 categories, no one highlighted there. That happens when we mix too much thematics, that give us a **blurred vector**

4th question depends how normal and well built is the sentence to compare, could be broke with unnatural sentences or different language that change how is embedding