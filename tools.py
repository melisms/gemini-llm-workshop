import os
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from rag import retriever, chain as rag_chain

load_dotenv()

general_model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
general_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Sen genel konularda uzman bir asistan olarak görev yapıyorsun."),
        ("human", "Soru: {question}")
    ]
)
general_chain = general_prompt | general_model | StrOutputParser()
@tool
def general_question_tool(question: str) -> str:
    """
    Genel konularda sorulara cevap verir.
    Günlük yaşam, teknoloji, eğitim, yemek ve MIL-STD standardı dışındaki konular hakkında bilgi sağlar.
    """
    response = general_chain.invoke({"question": question})
    return response

@tool
def mil_std_rag_tool(question: str) -> str:
    """
    RKT-MIL-STD-001 standardı ile ilgili sorulara cevap verir.
    Çalışma sıcaklığı, depolama sıcaklığı, nem, titreşim ve şok gibi konular hakkında bilgi sağlar.
    Teknik doküman sorularında bu tool kullanılmalıdır.
    """
    documents = retriever.invoke(question)
    context = "\n\n".join(document.page_content for document in documents)
    response = rag_chain.invoke({"context": context, "question": question})
    return response