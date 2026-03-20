from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY is missing")

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model="gpt-4.1-mini",
    input="Reply with exactly: Day 0 connection successful"
)

print("OpenAI API test succeeded GiulianoAl test .")
print("Response:")
print(response.output_text)