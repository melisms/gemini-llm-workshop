import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
google_api_key=os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY is not set in the environment variables.")

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)
prompt = ChatPromptTemplate(
    [
        ("system", "Sen teknik konularda uzman bir asistan olarak görev yapıyorsun."),
        ("human", 
        "Konu: {topic}\n")
    ]
)

messages = prompt.format_messages(
    topic="Büyül dil modelleri nedir? Tek cümleyle açıkla.")
response = model.invoke(messages)
print(response.content)