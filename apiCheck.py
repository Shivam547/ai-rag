from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
  api_key=os.getenv("OPENAI_API_KEY")
)

response = client.responses.create(
  model="gpt-6-luna",
  input="I just discovered the course. Can I join now?",
  store=True,
)

print(response.output_text)
