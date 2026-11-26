# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# model = ChatGroq(
#     model="openai/gpt-oss-120b",
#     # temperature=0
# )

# response = model.invoke("What is flower?")

# print(response.content)

from dotenv import load_dotenv
# google gemini chatmodel
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature = 0.3, max_tokens=20)

response = model.invoke("give")

print(response.content)

