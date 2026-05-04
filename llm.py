from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

load_dotenv()

llm_model = ChatGroq(groq_api_key = os.getenv("GROQ_API_KEY"),
               model="llama-3.3-70b-versatile")


if __name__ == "__main__":
    response = llm_model.invoke("what is main ingrediants in pakoda?")

    print(response)