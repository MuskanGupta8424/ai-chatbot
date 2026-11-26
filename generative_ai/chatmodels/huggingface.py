
import os
from pathlib import Path
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

# Load root .env file
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path, override=True)

# Read token
token = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

print("ENV EXISTS:", env_path.exists())
# print("TOKEN LOADED:", bool(token))

if not token:
    raise ValueError("Token missing. Check your .env file.")

# Initialize Hugging Face model
llm = HuggingFaceEndpoint(
    repo_id="LiquidAI/LFM3-1.7B",
    task="text-generation",
    huggingfacehub_api_token=token,
    max_new_tokens=256,
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("Why do parrots talk?")

print(response.content)
