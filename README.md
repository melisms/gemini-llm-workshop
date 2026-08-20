1. LLM Pratikleri
    1. Projenin oluşturulması ve sanal ortam
    python -m venv venv
    source venv/bin/activate
    2. Kütüphane kurulması
        langchain
        lanchain-google-genai
        python-dotenv
        pip install -r requirements.txt
    3. gemini api key
    4. ilk gemini çağrısı yapılması
2. RAG
    1. Proje yapısı
        mil_std_document.py
        create_vector_db.py
        rag.py
    2. kütüphane kur
        langchain-community
        langchain-text-splitters
        faiss-cpu
    3. mil-std doküman oluşturma
3. Agent
    1. kütüphane kur
        langgraph
    2. proje yapısı
        tools.py
        agent.py