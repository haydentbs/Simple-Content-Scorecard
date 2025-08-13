import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables (e.g., OPENAI_API_KEY, OPENAI_MODEL)
load_dotenv()


def get_llm() -> ChatOpenAI:
    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    temperature = float(os.getenv("OPENAI_TEMPERATURE", "0"))
    return ChatOpenAI(model=model_name, temperature=temperature)
