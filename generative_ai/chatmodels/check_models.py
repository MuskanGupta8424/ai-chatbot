
import os
import requests
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[1] / ".env"

load_dotenv(env_path, override=True)

token = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

print("ENV FILE EXISTS:", env_path.exists())
print("TOKEN FOUND:", bool(token))

token = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

if not token:
    raise ValueError("Hugging Face token not found!")

url = "https://router.huggingface.co/v1/models"

response = requests.get(
    url,
    headers={"Authorization": f"Bearer {token}"},
    timeout=30
)

print("Status:", response.status_code)
response.raise_for_status()

models = response.json().get("data", [])

print(f"\nTotal models found: {len(models)}\n")

for item in models[:30]:
    print("Model:", item.get("id"))
    print("Details:", item)
    print("-" * 50)
