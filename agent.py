import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from tools import general_question_tool, mil_std_rag_tool
load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
memory = InMemorySaver()
tools = [general_question_tool, mil_std_rag_tool]
agent = create_agent(
    model=model, 
    tools=tools, 
    system_prompt=
    """
    Sen teknik konularda uzman bir asistan olarak görev yapıyorsun. 
    Kullanıcıdan gelen sorulara, context içerisindeki bilgileri kullanarak cevap veriyorsun.
    RKT-MIL-STD-001 standardı ile ilgili sorulara cevap verirken, teknik doküman sorularında mil_std_rag_tool toolunu kullanıyorsun. 
    Günlük yaşam, teknoloji, eğitim, yemek ve MIL-STD standardı dışındaki konular hakkında bilgi verirken general_question_tool toolunu kullanıyorsun
    kullanıcının sorusu önceki konuşmada verilen bilgilerle ilgiliyse, önceki konuşmada verilen bilgileri kullanarak cevap veriyorsun.
    """,
    checkpointer=memory)

config = {
    "configurable": {"thread_id": "workshop-user-1" }
}
message_count = 0
while True:
    user_input = input("Kullanıcı: ").strip()
    result = agent.invoke(
        {
            "messages": [{"role": "user", "content": user_input}]
        }, config=config)
    new_messages = result["messages"][message_count:]
    message_count = len(result["messages"])
    selected_tool = []
    for message in new_messages:
        tool_calls = getattr(message, "tool_calls", [])
        if tool_calls:
            for tool_call in tool_calls:
                selected_tool.append(tool_call["name"])
    if selected_tool:
        print(f"Seçilen tool: {selected_tool}")
    else:
        print("Kullanılmadı.")
    response = result["messages"][-1].content
    print(response)