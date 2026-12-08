# Gemini LLM Workshop

<p align="center">
  <strong>Exploring LLMs, Retrieval-Augmented Generation (RAG), and AI Agents</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Google-Gemini-4285F4?logo=google" alt="Gemini">
  <img src="https://img.shields.io/badge/LangChain-Framework-green" alt="LangChain">
  <img src="https://img.shields.io/badge/LangGraph-AI%20Agents-orange" alt="LangGraph">
  <img src="https://img.shields.io/badge/FAISS-Vector%20Search-purple" alt="FAISS">
</p>

A hands-on AI development project built during the **Roketsan LEVEL UP AI Workshop**, exploring Google's Gemini models and practical implementations of Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and AI agents.

## Overview

This repository contains practical implementations demonstrating how to build LLM-powered applications using Google's Gemini API and the LangChain ecosystem.

The workshop progresses through three main stages:

- **LLM Fundamentals:** Connecting to Google's Gemini API, managing prompts, and generating responses.
- **Retrieval-Augmented Generation (RAG):** Building a document-based question-answering system using embeddings, FAISS, and semantic similarity search.
- **AI Agents:** Developing an intelligent agent with LangGraph that selects and uses different tools depending on the user's question.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | LLM inference and text generation |
| LangChain | LLM application development and orchestration |
| LangGraph | Agent workflows and conversation memory |
| Google Generative AI Embeddings | Text embedding generation |
| FAISS | Vector storage and similarity search |
| python-dotenv | Environment variable management |

## Project Structure

```text
gemini-llm-workshop/
│
├── main.py                # Basic Gemini LLM integration
├── mil_std_document.py    # Technical standard document data
├── create_vector_db.py    # Document processing and vector database creation
├── rag.py                 # Retrieval-Augmented Generation pipeline
├── tools.py               # Custom tools for the AI agent
├── agent.py               # LangGraph-based conversational AI agent
│
├── faiss_index/            # Generated FAISS vector database
├── requirements.txt        # Python dependencies
├── .env                    # API key configuration (not committed)
└── README.md
```

## 1. LLM Fundamentals

The first stage introduces direct interaction with Google's Gemini models through LangChain.

**Implementation (`main.py`):**
- Connects to the Gemini API.
- Configures the language model.
- Defines system and user prompts using `ChatPromptTemplate`.
- Sends prompts to the model and processes generated responses.

This stage establishes the foundation for building applications powered by Large Language Models.

## 2. Retrieval-Augmented Generation (RAG)

The second stage implements a document-based question-answering system using Retrieval-Augmented Generation.

The system retrieves relevant information from a technical standard document before generating an answer with Gemini.

**Implementation workflow:**

1. **Document Preparation:** Technical standard content is defined in `mil_std_document.py`.
2. **Text Splitting:** `RecursiveCharacterTextSplitter` divides the document into manageable chunks.
3. **Embedding Generation:** Google's `gemini-embedding-001` model converts text chunks into vector representations.
4. **Vector Storage:** FAISS stores the generated embeddings for efficient similarity search.
5. **Information Retrieval:** The retriever identifies the three most relevant document chunks for a given question.
6. **Response Generation:** Gemini generates an answer using the retrieved context.

**Key configurations:**
- Chunk size: 600 characters
- Chunk overlap: 100 characters
- Retrieval strategy: Similarity search
- Number of retrieved documents: 3

**Related files:**
- `mil_std_document.py`
- `create_vector_db.py`
- `rag.py`

## 3. AI Agents with LangGraph

The final stage combines LLM capabilities and RAG into a tool-enabled conversational AI agent.

The agent uses LangGraph and Google's Gemini model to determine which tool should handle each incoming question.

**Available Tools:**

| Tool | Description |
|---|---|
| `general_question_tool` | Handles general questions about technology, education, daily life, and other topics. |
| `mil_std_rag_tool` | Answers technical questions using the RAG pipeline and retrieved standard document content. |

**Agent Capabilities:**
- Dynamic tool selection based on user queries.
- Integration of general-purpose LLM responses and document-grounded answers.
- Conversation memory using LangGraph's `InMemorySaver`.
- Context-aware responses based on previous messages within a conversation.
- Interactive terminal-based communication.

**Related files:**
- `tools.py`
- `agent.py`

## Getting Started

### Prerequisites

- Python installed on your system.
- A Google Gemini API key.
- Internet connection for Gemini API requests.

### 1. Clone the Repository

```bash
git clone https://github.com/melisms/gemini-llm-workshop.git

cd gemini-llm-workshop
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Replace the placeholder with your actual Gemini API key.

### 5. Run the Examples

**Basic Gemini Integration**
```bash
python main.py
```

**Create the Vector Database**
```bash
python create_vector_db.py
```

**Run the RAG Pipeline**
```bash
python rag.py
```

**Start the AI Agent**
```bash
python agent.py
```

> **Note:** Generate the FAISS index before running the RAG pipeline or the AI agent for the first time. The index is stored locally in the `faiss_index/` directory.

## Learning Outcomes

Through this workshop, I explored and practiced:

- Integrating Large Language Models through the Gemini API.
- Designing prompts and working with structured prompt templates.
- Generating text embeddings and understanding semantic similarity.
- Implementing document-based retrieval systems with RAG.
- Building and querying vector databases using FAISS.
- Creating custom tools for LLM-powered applications.
- Developing tool-calling AI agents with LangGraph.
- Managing conversational context and memory.

## Acknowledgements

Developed as part of the **Roketsan LEVEL UP AI Workshop**.

This repository documents hands-on exercises and implementations developed while exploring modern LLM application architectures.

---

**Author:** [Melisa Muslu](https://github.com/melisms)

**Repository:** [gemini-llm-workshop](https://github.com/melisms/gemini-llm-workshop)
