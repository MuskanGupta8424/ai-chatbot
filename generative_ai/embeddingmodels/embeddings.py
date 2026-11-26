from langchain_huggingface import HuggingFaceEmbeddings

from dotenv import load_dotenv
load_dotenv()

# all-MiniLM-L6-v2
embeddings = HuggingFaceEmbeddings(
       model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)

# vector= embeddings.embed_query("You are using Embedding")
text=[
    'You are a good girl',
    'This is GenAI model'
]
vector = embeddings.embed_documents(text)
print(vector)
print("Vector dimensions:", len(vector))