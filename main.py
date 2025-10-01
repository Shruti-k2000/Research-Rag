import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # Loads variables from .env

if not os.environ.get("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found in environment or .env file.")

model = ChatGroq(
    groq_api_key=os.environ["GROQ_API_KEY"],
    model_name="llama-3.1-8b-instant"
)

response = model.invoke("Hello, world!")
print(response)