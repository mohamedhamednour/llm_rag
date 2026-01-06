from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="granite3.1-moe:latest",
)
