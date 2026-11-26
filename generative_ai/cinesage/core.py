from langchain_ollama import ChatOllama

chat_model = ChatOllama(
    model="mistral",
    temperature=0.7
)

result = chat_model.invoke("Tell me a joke")

print(result.content)