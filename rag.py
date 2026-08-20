import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
vector_store = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 3})
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", 
         """
         Sen teknik konularda uzman bir asistan olarak görev yapıyorsun.
         Kullanıcıdan gelen sorulara, context içerisindeki bilgileri kullanarak cevap veriyorsun.
         Context içerisinde cevap için gerekli bilgiler bulunmuyorsa, "Üzgünüm, bu konuda yeterli bilgiye sahip değilim." şeklinde cevap veriyorsun.
         """),
        ("human", 
         """
         CONTEXT: 
         {context}
         Soru: 
         {question}
         """
         )
    ]
)
output_parser = StrOutputParser()
chain = prompt | model | output_parser
question = "Elektronik kontrol biriminin maksimum sıcaklık toleransı nedir?"
documents = retriever.invoke(question)
context = "\n\n".join(document.page_content for document in documents)
response = chain.invoke({"context": context, "question": question})
print(response)