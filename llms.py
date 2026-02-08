from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Helper functions to get configured LLM clients
def get_chat_model(temperature: float = 0.7):
    return ChatGroq(
        api_key=GROQ_API_KEY,
        # deepseek-r1-distill-llama-70b
        model_name="openai/gpt-oss-120b",
        temperature=temperature,
    )

llm_groq=get_chat_model()

