import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    thinking_budget=0)

respuesta = llm.invoke("Dame 3 consejos breves para empezar como AI Engineer")
print(respuesta.text)