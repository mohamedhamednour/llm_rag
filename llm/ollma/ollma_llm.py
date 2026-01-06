from langchain_ollama import ChatOllama



llm = ChatOllama(
            model="granite3.1-moe:latest",
            temperature=0,
            num_ctx=8192,
            timeout=120
        )
        